# Create Tailwind CSS config
tailwind_config = '''/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {
      fontFamily: {
        'sans': ['Inter', 'ui-sans-serif', 'system-ui', '-apple-system', 'BlinkMacSystemFont', 'sans-serif'],
      },
      colors: {
        'lic-blue': '#1e3c72',
        'lic-gold': '#f7971e',
      },
      animation: {
        'float': 'float 6s ease-in-out infinite',
        'pulse-slow': 'pulse 4s cubic-bezier(0.4, 0, 0.6, 1) infinite',
      },
      keyframes: {
        float: {
          '0%, 100%': { transform: 'translateY(0px)' },
          '50%': { transform: 'translateY(-10px)' },
        }
      },
      perspective: {
        '1000': '1000px',
        '1500': '1500px',
      },
      rotate: {
        '12': '12deg',
        '15': '15deg',
        '18': '18deg',
      }
    },
  },
  plugins: [],
}'''

with open(f"{base_dir}/tailwind.config.js", "w") as f:
    f.write(tailwind_config)

# Create PostCSS config
postcss_config = '''module.exports = {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}'''

with open(f"{base_dir}/postcss.config.js", "w") as f:
    f.write(postcss_config)

print("✓ Created Tailwind and PostCSS configs")