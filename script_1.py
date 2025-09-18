# Copy the LIC logo to the public folder
import shutil

# Copy the attached image to lg.png in public folder
shutil.copy("1000116332.jpeg", f"{base_dir}/public/lg.png")
print("✓ Copied LIC logo to public/lg.png")

# Create package.json
package_json = {
    "name": "lic-agent-templates",
    "version": "1.0.0",
    "private": True,
    "dependencies": {
        "@testing-library/jest-dom": "^5.16.4",
        "@testing-library/react": "^13.3.0",
        "@testing-library/user-event": "^13.5.0",
        "@ffmpeg/core": "^0.12.4",
        "@ffmpeg/ffmpeg": "^0.12.7",
        "framer-motion": "^10.16.4",
        "html2canvas": "^1.4.1",
        "react": "^18.2.0",
        "react-dom": "^18.2.0",
        "react-scripts": "5.0.1",
        "web-vitals": "^2.1.4"
    },
    "scripts": {
        "start": "react-scripts start",
        "build": "react-scripts build",
        "test": "react-scripts test",
        "eject": "react-scripts eject",
        "analyze": "npx webpack-bundle-analyzer build/static/js/*.js"
    },
    "eslintConfig": {
        "extends": [
            "react-app",
            "react-app/jest"
        ]
    },
    "browserslist": {
        "production": [
            ">0.2%",
            "not dead",
            "not op_mini all"
        ],
        "development": [
            "last 1 chrome version",
            "last 1 firefox version",
            "last 1 safari version"
        ]
    },
    "devDependencies": {
        "autoprefixer": "^10.4.14",
        "postcss": "^8.4.24",
        "tailwindcss": "^3.3.2"
    }
}

with open(f"{base_dir}/package.json", "w") as f:
    json.dump(package_json, f, indent=2)

print("✓ Created package.json")