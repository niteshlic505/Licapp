# Create public/index.html
index_html = '''<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <link rel="icon" href="%PUBLIC_URL%/lg.png" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <meta name="theme-color" content="#1e3c72" />
    <meta
      name="description"
      content="LIC Agent Template Generator - Create professional marketing materials instantly"
    />
    <link rel="apple-touch-icon" href="%PUBLIC_URL%/lg.png" />
    <link rel="manifest" href="%PUBLIC_URL%/manifest.json" />
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <title>LIC Agent Templates</title>
  </head>
  <body>
    <noscript>You need to enable JavaScript to run this app.</noscript>
    <div id="root"></div>
  </body>
</html>'''

with open(f"{base_dir}/public/index.html", "w") as f:
    f.write(index_html)

# Create public/manifest.json
manifest_json = {
    "short_name": "LIC Templates",
    "name": "LIC Agent Template Generator",
    "icons": [
        {
            "src": "lg.png",
            "sizes": "64x64 32x32 24x24 16x16",
            "type": "image/png"
        }
    ],
    "start_url": ".",
    "display": "standalone",
    "theme_color": "#1e3c72",
    "background_color": "#ffffff"
}

with open(f"{base_dir}/public/manifest.json", "w") as f:
    json.dump(manifest_json, f, indent=2)

print("✓ Created public/index.html and manifest.json")