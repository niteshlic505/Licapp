# Create sample data and README
sample_agent_data = {
    "name": "Rajesh Kumar",
    "photo": "/samples/sample-agent.jpg",
    "plan": "Term Life Insurance",
    "tagline": "Your Trust, Our Commitment",
    "phone": "9876543210",
    "email": "rajesh.kumar@licagent.com"
}

# Save sample agent data
with open(f"{base_dir}/samples/sample-agent.json", "w") as f:
    json.dump(sample_agent_data, f, indent=2)

# Create README.md
readme_content = '''# LIC Agent Template Generator

A production-ready, mobile-first React application that allows LIC agents to create professional marketing materials instantly. Built with React, TailwindCSS, and Framer Motion.

## 🚀 Features

- **10 Professional Templates**: Mix of 2D and 3D styled templates
- **Mobile-First Design**: Responsive across all devices
- **Instant Generation**: Upload photo + enter name → instant preview
- **Multiple Export Formats**: PNG, WebP, JPEG with quality options
- **Social Sharing**: One-click sharing to WhatsApp, Facebook, Instagram
- **Performance Optimized**: Lighthouse score >= 85 on mobile
- **No Authentication**: Free access, no login required

## 📦 Quick Start

### Prerequisites
- Node.js 18+ and npm

### Installation & Development

```bash
# Clone the repository
git clone <repository-url>
cd lic-agent-templates

# Install dependencies
npm ci

# Start development server
npm start
```

Visit `http://localhost:3000` to see the application.

### Production Build

```bash
# Create production build
npm run build

# The build folder contains optimized static files ready for deployment
```

## 🚀 Deployment

### Netlify Deployment

1. **Automatic**: Push to GitHub and connect to Netlify
2. **Manual**: 
   ```bash
   npm run build
   netlify deploy --prod --dir=build
   ```

The `netlify.toml` file is preconfigured for automatic deployment.

### Build Configuration

The application is configured with:
- Build command: `npm ci && npm run build`
- Publish directory: `build`
- Node.js version: 18
- Automatic redirects for SPA routing

## 📋 Template Structure

Templates are stored in two formats:

### JSON Configuration (`/templates/*.json`)
```json
{
  "id": "template-id",
  "title": "Template Name",
  "category": "professional|festive|social|luxury",
  "aspect": "1080x1350",
  "is3D": true,
  "placeholders": [
    {
      "key": "photo",
      "x": 120,
      "y": 200,
      "w": 360,
      "h": 360,
      "shape": "circle"
    },
    {
      "key": "name",
      "x": 520,
      "y": 220,
      "fontSize": 32,
      "fontWeight": "bold"
    }
  ],
  "styles": {
    "bgGradient": "linear-gradient(...)",
    "shadow": "deep",
    "perspective": 12,
    "borderRadius": 20
  }
}
```

### Supported Placeholders
- `{{photo}}`: User uploaded photo
- `{{name}}`: Agent name
- `{{logo}}`: LIC logo (auto-applied)
- `{{plan}}`: Insurance plan type
- `{{tagline}}`: Marketing tagline
- `{{date}}`: Current date

## 🎨 Available Templates

1. **Diwali 3D Card** - Festive template with 3D effects
2. **Professional Blue 3D** - Corporate template
3. **WhatsApp Status** - Vertical social media format
4. **Golden Premium 3D** - Luxury template with gold theme
5. **Corporate Modern** - Clean business design
6. **Holi Festival 3D** - Colorful festive template
7. **Instagram Post** - Square social media format
8. **Elegant Purple 3D** - Sophisticated design
9. **Facebook Cover** - Landscape social media format
10. **Luxury Gold 3D** - Premium gold template

## ⚡ Performance Optimizations

### Bundle Size Optimization
- Code splitting with React.lazy()
- Tree shaking for unused code
- Image optimization with responsive loading
- Target: Initial JS bundle ≤ 400KB gzipped

### Runtime Performance
- Lazy loading for template thumbnails
- Memoized components to prevent re-renders
- Optimized canvas rendering for image generation
- Debounced user inputs

### Build Analysis
```bash
npm run analyze
```

## 🧪 Testing

```bash
# Run all tests
npm test

# Run tests with coverage
npm test -- --coverage

# Run specific test file
npm test templateUtils.test.js
```

### Test Coverage
- ✅ Template validation
- ✅ Placeholder replacement
- ✅ Image generation utilities
- ✅ Category filtering

## 📱 Mobile Optimization

- Touch-friendly interface with minimum 44px touch targets
- Optimized image loading for mobile bandwidth
- Responsive grid layouts
- Mobile-specific share buttons
- PWA capabilities with app manifest

## 🔧 Configuration

### Environment Variables
Create `.env.local` for custom configuration:
```
REACT_APP_VERSION=1.0.0
REACT_APP_BUILD_DATE=2024-01-01
```

### Customizing Templates
1. Add new template JSON to `/templates/`
2. Update template loading in `TemplateGallery.js`
3. Rebuild and deploy

## 🎥 Video Generation (Future Enhancement)

Current implementation focuses on static images. For video generation:

### Client-side (Current Fallback)
- Uses canvas animation frames
- Limited by browser capabilities
- Suitable for simple animations

### Server-side (Recommended for Production)
```bash
# Install FFmpeg on server
apt-get install ffmpeg

# Generate video from image frames
ffmpeg -i frame_%03d.png -c:v libx264 -r 30 -pix_fmt yuv420p output.mp4
```

### Serverless Video Generation
- Use Netlify Functions with FFmpeg layer
- AWS Lambda with FFmpeg binary
- Cloudinary video API integration

## 🛠️ Technical Stack

- **Frontend**: React 18, TailwindCSS 3
- **Animations**: Framer Motion
- **Image Processing**: html2canvas
- **Build**: Create React App
- **Deployment**: Netlify
- **Testing**: Jest, React Testing Library

## 📊 Lighthouse Performance Targets

- **Performance**: ≥ 85 (Mobile)
- **Accessibility**: ≥ 95
- **Best Practices**: ≥ 90
- **SEO**: ≥ 85

## 🤝 Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature/new-feature`
3. Commit changes: `git commit -am 'Add new feature'`
4. Push to branch: `git push origin feature/new-feature`
5. Submit pull request

## 📄 License

MIT License - see LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue in GitHub repository
- Check existing documentation
- Review test files for usage examples

## 🔄 Continuous Integration

The project includes GitHub Actions workflow:
- Runs on push to main/develop branches
- Installs dependencies with `npm ci`
- Runs test suite with coverage
- Creates production build
- Stores build artifacts

Build status and deployment logs are available in the GitHub Actions tab.
'''

with open(f"{base_dir}/README.md", "w") as f:
    f.write(readme_content)

print("✓ Created comprehensive README.md")
print("✓ Created sample agent data")