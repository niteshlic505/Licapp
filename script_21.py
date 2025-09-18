# Create .gitignore file
gitignore_content = '''# Dependencies
/node_modules
/.pnp
.pnp.js

# Testing
/coverage

# Production
/build

# Misc
.DS_Store
.env.local
.env.development.local
.env.test.local
.env.production.local

# Logs
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# Runtime data
pids
*.pid
*.seed
*.pid.lock

# Optional npm cache directory
.npm

# Optional REPL history
.node_repl_history

# Output of 'npm pack'
*.tgz

# dotenv environment variables file
.env

# IDE files
.vscode/
.idea/
*.swp
*.swo

# OS generated files
Thumbs.db
ehthumbs.db

# Temporary files
*.tmp
*.temp
'''

with open(f"{base_dir}/.gitignore", "w") as f:
    f.write(gitignore_content)

# Create .env example file
env_example = '''# LIC Agent Template Generator Environment Variables
# Copy this file to .env.local and modify as needed

REACT_APP_VERSION=1.0.0
REACT_APP_BUILD_DATE=2024-01-01
REACT_APP_AUTHOR=LIC Agent Template Generator

# Optional: Analytics tracking
# REACT_APP_GA_TRACKING_ID=your-google-analytics-id

# Optional: Custom API endpoints
# REACT_APP_API_BASE_URL=https://your-api-endpoint.com
'''

with open(f"{base_dir}/.env.example", "w") as f:
    f.write(env_example)

print("✓ Created .gitignore and .env.example")