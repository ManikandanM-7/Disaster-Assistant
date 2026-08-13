/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
        display: ['DM Sans', 'sans-serif'],
      },
      colors: {
        base: {
          DEFAULT: '#0a0a0f',
          surface: '#12121a',
          card: '#1a1a26',
          border: '#2a2a3d',
        },
        accent: {
          DEFAULT: '#ef4444',
          muted: '#991b1b',
          glow: 'rgba(239, 68, 68, 0.15)',
        },
        text: {
          primary: '#f0f0f5',
          secondary: '#8888aa',
          muted: '#55556a',
        },
        severity: {
          1: '#22c55e',
          2: '#84cc16',
          3: '#f59e0b',
          4: '#ef4444',
          5: '#991b1b',
        }
      },
      animation: {
        'fade-in': 'fadeIn 0.4s ease-out',
        'slide-up': 'slideUp 0.5s ease-out',
        'pulse-slow': 'pulse 3s ease-in-out infinite',
      },
      keyframes: {
        fadeIn: { '0%': { opacity: '0' }, '100%': { opacity: '1' } },
        slideUp: { '0%': { opacity: '0', transform: 'translateY(20px)' }, '100%': { opacity: '1', transform: 'translateY(0)' } },
      },
    },
  },
  plugins: [],
}
