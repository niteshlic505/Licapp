# Create netlify.toml
netlify_toml = """[build]
  publish = "build"
  command = "npm ci && npm run build"

[[redirects]]
  from = "/*"
  to = "/index.html"
  status = 200

[build.environment]
  NODE_VERSION = "18"
  NPM_FLAGS = "--production=false"

[[headers]]
  for = "/static/*"
  [headers.values]
    cache-control = "public, max-age=31536000, immutable"

[[headers]]
  for = "*.js"
  [headers.values]
    cache-control = "public, max-age=31536000"
    
[[headers]]
  for = "*.css"
  [headers.values]
    cache-control = "public, max-age=31536000"
"""

with open(f"{base_dir}/netlify.toml", "w") as f:
    f.write(netlify_toml)

print("✓ Created netlify.toml")