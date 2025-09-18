# Create 10 template JSON files
templates = [
    {
        "id": "festive-diwali-01",
        "title": "Diwali 3D Card",
        "category": "festive",
        "aspect": "1080x1350",
        "is3D": True,
        "placeholders": [
            {"key": "photo", "x": 120, "y": 200, "w": 360, "h": 360, "shape": "circle"},
            {"key": "name", "x": 520, "y": 220, "fontSize": 32, "fontWeight": "bold"},
            {"key": "logo", "x": 50, "y": 50, "w": 120, "h": 120},
            {"key": "plan", "x": 520, "y": 280, "fontSize": 24},
            {"key": "tagline", "x": 520, "y": 320, "fontSize": 18}
        ],
        "styles": {
            "bgGradient": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
            "shadow": "deep",
            "perspective": 12,
            "borderRadius": 20
        }
    },
    {
        "id": "professional-blue-01",
        "title": "Professional Blue 3D",
        "category": "professional",
        "aspect": "1080x1080",
        "is3D": True,
        "placeholders": [
            {"key": "photo", "x": 100, "y": 150, "w": 300, "h": 300, "shape": "circle"},
            {"key": "name", "x": 450, "y": 200, "fontSize": 28, "fontWeight": "bold"},
            {"key": "logo", "x": 450, "y": 50, "w": 100, "h": 100},
            {"key": "plan", "x": 450, "y": 250, "fontSize": 22},
            {"key": "tagline", "x": 450, "y": 290, "fontSize": 16}
        ],
        "styles": {
            "bgGradient": "linear-gradient(145deg, #1e3c72 0%, #2a5298 100%)",
            "shadow": "deep",
            "perspective": 15,
            "borderRadius": 25
        }
    },
    {
        "id": "whatsapp-status-01",
        "title": "WhatsApp Status",
        "category": "social",
        "aspect": "1080x1920",
        "is3D": False,
        "placeholders": [
            {"key": "photo", "x": 340, "y": 400, "w": 400, "h": 400, "shape": "circle"},
            {"key": "name", "x": 540, "y": 850, "fontSize": 36, "fontWeight": "bold", "textAlign": "center"},
            {"key": "logo", "x": 100, "y": 100, "w": 150, "h": 150},
            {"key": "plan", "x": 540, "y": 920, "fontSize": 28, "textAlign": "center"},
            {"key": "tagline", "x": 540, "y": 1000, "fontSize": 24, "textAlign": "center"}
        ],
        "styles": {
            "bgGradient": "linear-gradient(180deg, #ff9a9e 0%, #fecfef 50%, #fecfef 100%)",
            "shadow": "medium",
            "borderRadius": 0
        }
    },
    {
        "id": "golden-premium-3d",
        "title": "Golden Premium 3D",
        "category": "premium",
        "aspect": "1080x1350",
        "is3D": True,
        "placeholders": [
            {"key": "photo", "x": 200, "y": 300, "w": 350, "h": 350, "shape": "circle"},
            {"key": "name", "x": 600, "y": 400, "fontSize": 30, "fontWeight": "bold"},
            {"key": "logo", "x": 600, "y": 200, "w": 120, "h": 120},
            {"key": "plan", "x": 600, "y": 450, "fontSize": 24},
            {"key": "tagline", "x": 600, "y": 500, "fontSize": 20}
        ],
        "styles": {
            "bgGradient": "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)",
            "shadow": "deep",
            "perspective": 18,
            "borderRadius": 30
        }
    },
    {
        "id": "corporate-modern",
        "title": "Corporate Modern",
        "category": "corporate",
        "aspect": "1200x630",
        "is3D": False,
        "placeholders": [
            {"key": "photo", "x": 80, "y": 165, "w": 300, "h": 300, "shape": "square"},
            {"key": "name", "x": 420, "y": 200, "fontSize": 32, "fontWeight": "bold"},
            {"key": "logo", "x": 420, "y": 100, "w": 100, "h": 100},
            {"key": "plan", "x": 420, "y": 260, "fontSize": 24},
            {"key": "tagline", "x": 420, "y": 310, "fontSize": 18}
        ],
        "styles": {
            "bgGradient": "linear-gradient(90deg, #667eea 0%, #764ba2 100%)",
            "shadow": "medium",
            "borderRadius": 15
        }
    },
    {
        "id": "festive-holi-3d",
        "title": "Holi Festival 3D",
        "category": "festive",
        "aspect": "1080x1080",
        "is3D": True,
        "placeholders": [
            {"key": "photo", "x": 300, "y": 200, "w": 400, "h": 400, "shape": "circle"},
            {"key": "name", "x": 540, "y": 650, "fontSize": 34, "fontWeight": "bold", "textAlign": "center"},
            {"key": "logo", "x": 50, "y": 50, "w": 120, "h": 120},
            {"key": "plan", "x": 540, "y": 720, "fontSize": 26, "textAlign": "center"},
            {"key": "tagline", "x": 540, "y": 780, "fontSize": 20, "textAlign": "center"}
        ],
        "styles": {
            "bgGradient": "linear-gradient(135deg, #ff9a56 0%, #ffad56 100%)",
            "shadow": "deep",
            "perspective": 20,
            "borderRadius": 25
        }
    },
    {
        "id": "instagram-post",
        "title": "Instagram Post",
        "category": "social",
        "aspect": "1080x1080",
        "is3D": False,
        "placeholders": [
            {"key": "photo", "x": 150, "y": 150, "w": 350, "h": 350, "shape": "circle"},
            {"key": "name", "x": 540, "y": 250, "fontSize": 30, "fontWeight": "bold"},
            {"key": "logo", "x": 540, "y": 150, "w": 120, "h": 120},
            {"key": "plan", "x": 540, "y": 300, "fontSize": 24},
            {"key": "tagline", "x": 540, "y": 350, "fontSize": 18}
        ],
        "styles": {
            "bgGradient": "linear-gradient(45deg, #405de6, #5851db, #833ab4, #c13584, #e1306c, #fd1d1d)",
            "shadow": "medium",
            "borderRadius": 20
        }
    },
    {
        "id": "elegant-purple-3d",
        "title": "Elegant Purple 3D",
        "category": "elegant",
        "aspect": "1080x1350",
        "is3D": True,
        "placeholders": [
            {"key": "photo", "x": 200, "y": 250, "w": 380, "h": 380, "shape": "circle"},
            {"key": "name", "x": 620, "y": 350, "fontSize": 32, "fontWeight": "bold"},
            {"key": "logo", "x": 620, "y": 200, "w": 140, "h": 140},
            {"key": "plan", "x": 620, "y": 400, "fontSize": 26},
            {"key": "tagline", "x": 620, "y": 450, "fontSize": 20}
        ],
        "styles": {
            "bgGradient": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
            "shadow": "deep",
            "perspective": 16,
            "borderRadius": 28
        }
    },
    {
        "id": "facebook-cover",
        "title": "Facebook Cover",
        "category": "social",
        "aspect": "1200x630",
        "is3D": False,
        "placeholders": [
            {"key": "photo", "x": 100, "y": 165, "w": 300, "h": 300, "shape": "circle"},
            {"key": "name", "x": 450, "y": 200, "fontSize": 36, "fontWeight": "bold"},
            {"key": "logo", "x": 450, "y": 100, "w": 120, "h": 120},
            {"key": "plan", "x": 450, "y": 260, "fontSize": 28},
            {"key": "tagline", "x": 450, "y": 320, "fontSize": 22}
        ],
        "styles": {
            "bgGradient": "linear-gradient(90deg, #4267B2 0%, #898F9C 100%)",
            "shadow": "medium",
            "borderRadius": 10
        }
    },
    {
        "id": "luxury-gold-3d",
        "title": "Luxury Gold 3D",
        "category": "luxury",
        "aspect": "1080x1350",
        "is3D": True,
        "placeholders": [
            {"key": "photo", "x": 150, "y": 300, "w": 400, "h": 400, "shape": "circle"},
            {"key": "name", "x": 600, "y": 400, "fontSize": 34, "fontWeight": "bold"},
            {"key": "logo", "x": 600, "y": 250, "w": 150, "h": 150},
            {"key": "plan", "x": 600, "y": 460, "fontSize": 26},
            {"key": "tagline", "x": 600, "y": 510, "fontSize": 22}
        ],
        "styles": {
            "bgGradient": "linear-gradient(135deg, #f7971e 0%, #ffd200 100%)",
            "shadow": "deep",
            "perspective": 22,
            "borderRadius": 35
        }
    }
]

# Save templates
for template in templates:
    with open(f"{base_dir}/templates/{template['id']}.json", "w") as f:
        json.dump(template, f, indent=2)

print(f"✓ Created {len(templates)} template JSON files")

# List created templates
for template in templates:
    print(f"  - {template['id']}: {template['title']} ({'3D' if template['is3D'] else '2D'})")