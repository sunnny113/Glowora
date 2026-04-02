from __future__ import annotations

import json
import sqlite3
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from typing import Iterator

from backend.models import AffiliateProduct, utc_now


class StorageService:
    def __init__(self, database_path: Path, database_url: str = "") -> None:
        self.database_path = Path(database_path)
        self.database_url = database_url.strip()
        self.is_postgres = self.database_url.startswith("postgres")

    @contextmanager
    def _connect(self) -> Iterator:
        if self.is_postgres:
            from psycopg import connect
            from psycopg.rows import dict_row

            connection = connect(self.database_url, row_factory=dict_row)
        else:
            connection = sqlite3.connect(self.database_path)
            connection.row_factory = sqlite3.Row
            connection.execute("PRAGMA journal_mode=WAL;")
            connection.execute("PRAGMA foreign_keys=ON;")
        try:
            yield connection
        finally:
            connection.close()

    def initialize(self) -> None:
        with self._connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS products (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    price REAL NOT NULL,
                    affiliate_link TEXT NOT NULL,
                    image TEXT NOT NULL,
                    source TEXT NOT NULL,
                    description TEXT NOT NULL DEFAULT '',
                    category TEXT NOT NULL,
                    product_type TEXT NOT NULL DEFAULT 'beauty',
                    tags TEXT NOT NULL DEFAULT '[]',
                    benefits TEXT NOT NULL DEFAULT '[]',
                    currency TEXT NOT NULL DEFAULT 'INR',
                    inventory_left INTEGER NOT NULL DEFAULT 0,
                    is_trending INTEGER NOT NULL DEFAULT 0,
                    score REAL NOT NULL DEFAULT 0,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS delivery_log (
                    product_id TEXT NOT NULL,
                    channel TEXT NOT NULL,
                    status TEXT NOT NULL,
                    attempts INTEGER NOT NULL DEFAULT 0,
                    response_message TEXT NOT NULL DEFAULT '',
                    posted_at TEXT,
                    updated_at TEXT NOT NULL,
                    PRIMARY KEY (product_id, channel),
                    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
                );
                """
            )
            connection.commit()

    def upsert_products(self, products: list[AffiliateProduct]) -> None:
        if not products:
            return

        placeholder = "%s" if self.is_postgres else "?"
        with self._connect() as connection:
            cursor = connection.cursor()
            cursor.executemany(
                f"""
                INSERT INTO products (
                    id, title, price, affiliate_link, image, source, description, category,
                    product_type, tags, benefits, currency, inventory_left, is_trending,
                    score, created_at, updated_at
                ) VALUES (
                    {", ".join([placeholder] * 17)}
                )
                ON CONFLICT(id) DO UPDATE SET
                    title = excluded.title,
                    price = excluded.price,
                    affiliate_link = excluded.affiliate_link,
                    image = excluded.image,
                    source = excluded.source,
                    description = excluded.description,
                    category = excluded.category,
                    product_type = excluded.product_type,
                    tags = excluded.tags,
                    benefits = excluded.benefits,
                    currency = excluded.currency,
                    inventory_left = excluded.inventory_left,
                    is_trending = excluded.is_trending,
                    score = excluded.score,
                    updated_at = excluded.updated_at;
                """,
                [self._product_params(product) for product in products],
            )
            connection.commit()

    def replace_catalog(self, products: list[AffiliateProduct]) -> None:
        if not products:
            return

        self.upsert_products(products)
        current_ids = [product.id for product in products]
        placeholders = ", ".join(["%s" if self.is_postgres else "?"] * len(current_ids))

        with self._connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                f"DELETE FROM products WHERE id NOT IN ({placeholders})",
                current_ids,
            )
            connection.commit()

    def list_products(self, category: str | None = None, limit: int = 24) -> list[AffiliateProduct]:
        query = """
            SELECT * FROM products
            {where_clause}
            ORDER BY is_trending DESC, score DESC, updated_at DESC
            LIMIT ?
        """
        params: list[object] = []
        where_clause = ""
        if category and category != "all":
            if category == "budget":
                where_clause = f"WHERE price <= {'%s' if self.is_postgres else '?'}"
                params.append(499)
            else:
                where_clause = f"WHERE category = {'%s' if self.is_postgres else '?'}"
                params.append(category)
        params.append(limit)
        limit_placeholder = "%s" if self.is_postgres else "?"

        with self._connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(
                query.format(where_clause=where_clause).replace("LIMIT ?", f"LIMIT {limit_placeholder}"),
                params,
            ).fetchall()
        return [self._row_to_product(row) for row in rows]

    def list_featured_products(self, limit: int = 6) -> list[AffiliateProduct]:
        with self._connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(
                f"""
                SELECT * FROM products
                ORDER BY is_trending DESC, score DESC, RANDOM()
                LIMIT {'%s' if self.is_postgres else '?'}
                """,
                (limit,),
            ).fetchall()
        return [self._row_to_product(row) for row in rows]

    def list_category_summary(self) -> list[dict]:
        with self._connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(
                """
                SELECT category, COUNT(*) AS total
                FROM products
                GROUP BY category
                ORDER BY total DESC, category ASC
                """
            ).fetchall()
        categories = [{"slug": "all", "label": "All Deals", "total": self.total_products()}]
        categories.extend(
            {
                "slug": row["category"],
                "label": row["category"].title(),
                "total": row["total"],
            }
            for row in rows
        )
        categories.append({"slug": "budget", "label": "Budget", "total": self.count_under_budget()})
        unique = {}
        for item in categories:
            unique[item["slug"]] = item
        return list(unique.values())

    def total_products(self) -> int:
        with self._connect() as connection:
            cursor = connection.cursor()
            row = cursor.execute("SELECT COUNT(*) AS total FROM products").fetchone()
        return int(row["total"]) if row else 0

    def count_under_budget(self, threshold: int = 499) -> int:
        with self._connect() as connection:
            cursor = connection.cursor()
            row = cursor.execute(
                f"SELECT COUNT(*) AS total FROM products WHERE price <= {'%s' if self.is_postgres else '?'}",
                (threshold,),
            ).fetchone()
        return int(row["total"]) if row else 0

    def get_publish_queue(self, enabled_channels: list[str], limit: int = 24) -> list[AffiliateProduct]:
        with self._connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(
                f"""
                SELECT * FROM products
                ORDER BY is_trending DESC, score DESC, RANDOM()
                LIMIT {'%s' if self.is_postgres else '?'}
                """,
                (max(limit * 3, 12),),
            ).fetchall()

        queue: list[AffiliateProduct] = []
        for row in rows:
            product = self._row_to_product(row)
            delivered = self.delivery_state(product.id)
            if any(delivered.get(channel) != "success" for channel in enabled_channels):
                queue.append(product)
            if len(queue) >= limit:
                break
        return queue

    def delivery_state(self, product_id: str) -> dict[str, str]:
        with self._connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(
                f"SELECT channel, status FROM delivery_log WHERE product_id = {'%s' if self.is_postgres else '?'}",
                (product_id,),
            ).fetchall()
        return {row["channel"]: row["status"] for row in rows}

    def mark_delivery(self, product_id: str, channel: str, status: str, response_message: str = "") -> None:
        timestamp = utc_now().isoformat()
        posted_at = timestamp if status == "success" else None
        with self._connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                f"""
                INSERT INTO delivery_log (
                    product_id, channel, status, attempts, response_message, posted_at, updated_at
                ) VALUES ({'%s' if self.is_postgres else '?'}, {'%s' if self.is_postgres else '?'}, {'%s' if self.is_postgres else '?'}, 1, {'%s' if self.is_postgres else '?'}, {'%s' if self.is_postgres else '?'}, {'%s' if self.is_postgres else '?'})
                ON CONFLICT(product_id, channel) DO UPDATE SET
                    status = excluded.status,
                    attempts = delivery_log.attempts + 1,
                    response_message = excluded.response_message,
                    posted_at = COALESCE(excluded.posted_at, delivery_log.posted_at),
                    updated_at = excluded.updated_at;
                """,
                (product_id, channel, status, response_message, posted_at, timestamp),
            )
            connection.commit()

    def last_updated_at(self) -> str:
        with self._connect() as connection:
            cursor = connection.cursor()
            row = cursor.execute("SELECT MAX(updated_at) AS updated_at FROM products").fetchone()
        return row["updated_at"] if row and row["updated_at"] else utc_now().isoformat()

    def _product_params(self, product: AffiliateProduct) -> tuple:
        return (
            product.id,
            product.title,
            product.price,
            product.affiliate_link,
            product.image,
            product.source,
            product.description,
            product.category,
            product.product_type,
            json.dumps(product.tags),
            json.dumps(product.benefits),
            product.currency,
            product.inventory_left,
            int(product.is_trending),
            product.score,
            product.created_at.isoformat(),
            product.updated_at.isoformat(),
        )

    def _row_to_product(self, row: sqlite3.Row) -> AffiliateProduct:
        return AffiliateProduct(
            id=row["id"],
            title=row["title"],
            price=row["price"],
            affiliate_link=row["affiliate_link"],
            image=row["image"],
            source=row["source"],
            description=row["description"],
            category=row["category"],
            product_type=row["product_type"],
            tags=json.loads(row["tags"]),
            benefits=json.loads(row["benefits"]),
            currency=row["currency"],
            inventory_left=row["inventory_left"],
            is_trending=bool(row["is_trending"]),
            score=row["score"],
            created_at=datetime.fromisoformat(row["created_at"]),
            updated_at=datetime.fromisoformat(row["updated_at"]),
        )
