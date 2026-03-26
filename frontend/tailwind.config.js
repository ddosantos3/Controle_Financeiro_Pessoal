/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,vue}"],
  theme: {
    extend: {
      colors: {
        ink: {
          900: "rgb(var(--color-ink-900) / <alpha-value>)",
          800: "rgb(var(--color-ink-800) / <alpha-value>)",
          700: "rgb(var(--color-ink-700) / <alpha-value>)",
          600: "rgb(var(--color-ink-600) / <alpha-value>)",
        },
        surface: "rgb(var(--color-surface) / <alpha-value>)",
        surface2: "rgb(var(--color-surface2) / <alpha-value>)",
        stroke: "rgb(var(--color-stroke) / <alpha-value>)",
        accent: "rgb(var(--color-accent) / <alpha-value>)",
        accentDark: "rgb(var(--color-accent-dark) / <alpha-value>)",
        accentDeep: "rgb(var(--color-accent-deep) / <alpha-value>)",
        tealMuted: "rgb(var(--color-teal-muted) / <alpha-value>)",
        info: "rgb(var(--color-info) / <alpha-value>)",
        warning: "rgb(var(--color-warning) / <alpha-value>)",
        text: "rgb(var(--color-text) / <alpha-value>)",
        muted: "rgb(var(--color-muted) / <alpha-value>)",
        contrast: "rgb(var(--color-contrast) / <alpha-value>)",
      },
      fontFamily: {
        display: ["\"Space Grotesk\"", "sans-serif"],
        body: ["\"Manrope\"", "sans-serif"],
      },
      boxShadow: {
        glow: "0 0 30px rgba(0, 246, 104, 0.15)",
        card: "0 16px 40px rgba(0, 0, 0, 0.45)",
      },
      borderRadius: {
        xl: "18px",
        "2xl": "22px",
      },
    },
  },
  plugins: [],
};
