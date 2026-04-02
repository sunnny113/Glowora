/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        blush: "#FFC0CB",
        petal: "#FFB6C1",
        pearl: "#FFF7FB",
        lavenderMist: "#F5EFFF",
        roseGold: "#C68B7B",
        mauveInk: "#5A4155",
        sand: "#FFF2EE",
      },
      fontFamily: {
        display: ['"Cormorant Garamond"', "serif"],
        sans: ['"Plus Jakarta Sans"', "sans-serif"],
      },
      boxShadow: {
        luxe: "0 30px 70px rgba(198, 139, 123, 0.18)",
        glass: "0 18px 45px rgba(109, 78, 95, 0.12)",
        float: "0 14px 35px rgba(255, 182, 193, 0.35)",
      },
      backgroundImage: {
        halo: "radial-gradient(circle at top, rgba(255, 192, 203, 0.6), transparent 40%), radial-gradient(circle at bottom right, rgba(245, 239, 255, 0.9), transparent 35%), linear-gradient(180deg, #fffafc 0%, #fff4f7 45%, #fff 100%)",
      },
      animation: {
        drift: "drift 9s ease-in-out infinite",
        glow: "glow 3s ease-in-out infinite",
      },
      keyframes: {
        drift: {
          "0%, 100%": { transform: "translateY(0px)" },
          "50%": { transform: "translateY(-10px)" },
        },
        glow: {
          "0%, 100%": { boxShadow: "0 0 0 rgba(255, 192, 203, 0.0)" },
          "50%": { boxShadow: "0 0 30px rgba(255, 192, 203, 0.4)" },
        },
      },
    },
  },
  plugins: [],
};
