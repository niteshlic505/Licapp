# Create TemplateRenderer component
template_renderer = '''import React from 'react';

const TemplateRenderer = ({ template, userData, scale = 1 }) => {
  if (!template) return null;

  const [width, height] = template.aspect.split('x').map(Number);
  
  const containerStyle = {
    width: `${width * scale}px`,
    height: `${height * scale}px`,
    background: template.styles.bgGradient,
    borderRadius: template.styles.borderRadius ? `${template.styles.borderRadius * scale}px` : 0,
    position: 'relative',
    overflow: 'hidden',
    transformStyle: 'preserve-3d',
    transform: template.is3D ? 'perspective(1000px) rotateX(2deg) rotateY(2deg)' : 'none',
  };

  const getPlaceholderStyle = (placeholder) => ({
    position: 'absolute',
    left: `${placeholder.x * scale}px`,
    top: `${placeholder.y * scale}px`,
    width: `${placeholder.w * scale}px`,
    height: `${placeholder.h * scale}px`,
    fontSize: placeholder.fontSize ? `${placeholder.fontSize * scale}px` : 'inherit',
    fontWeight: placeholder.fontWeight || 'normal',
    textAlign: placeholder.textAlign || 'left',
    display: 'flex',
    alignItems: 'center',
    justifyContent: placeholder.textAlign === 'center' ? 'center' : 'flex-start',
  });

  const renderPlaceholder = (placeholder) => {
    switch (placeholder.key) {
      case 'photo':
        return userData.photo ? (
          <img
            key={placeholder.key}
            src={userData.photo}
            alt="User"
            style={{
              ...getPlaceholderStyle(placeholder),
              borderRadius: placeholder.shape === 'circle' ? '50%' : 0,
              objectFit: 'cover',
              border: '2px solid rgba(255,255,255,0.3)',
            }}
          />
        ) : (
          <div
            key={placeholder.key}
            style={{
              ...getPlaceholderStyle(placeholder),
              backgroundColor: 'rgba(255,255,255,0.3)',
              borderRadius: placeholder.shape === 'circle' ? '50%' : '8px',
              border: '2px dashed rgba(255,255,255,0.5)',
            }}
            className="flex items-center justify-center"
          >
            <svg style={{ width: `${Math.min(placeholder.w, placeholder.h) * scale * 0.4}px` }} fill="rgba(255,255,255,0.7)" viewBox="0 0 20 20">
              <path fillRule="evenodd" d="M10 9a3 3 0 100-6 3 3 0 000 6zm-7 9a7 7 0 1114 0H3z" clipRule="evenodd" />
            </svg>
          </div>
        );

      case 'logo':
        return (
          <img
            key={placeholder.key}
            src="/lg.png"
            alt="LIC Logo"
            style={{
              ...getPlaceholderStyle(placeholder),
              objectFit: 'contain',
              filter: 'drop-shadow(0 2px 4px rgba(0,0,0,0.3))',
            }}
          />
        );

      case 'name':
        return (
          <div
            key={placeholder.key}
            style={{
              ...getPlaceholderStyle(placeholder),
              color: 'white',
              textShadow: '2px 2px 4px rgba(0,0,0,0.5)',
              fontFamily: 'Inter, sans-serif',
            }}
          >
            {userData.name || 'Your Name'}
          </div>
        );

      case 'plan':
        return (
          <div
            key={placeholder.key}
            style={{
              ...getPlaceholderStyle(placeholder),
              color: 'rgba(255,255,255,0.9)',
              textShadow: '1px 1px 2px rgba(0,0,0,0.5)',
              fontFamily: 'Inter, sans-serif',
            }}
          >
            {userData.plan || 'Insurance Plan'}
          </div>
        );

      case 'tagline':
        return (
          <div
            key={placeholder.key}
            style={{
              ...getPlaceholderStyle(placeholder),
              color: 'rgba(255,255,255,0.8)',
              textShadow: '1px 1px 2px rgba(0,0,0,0.5)',
              fontFamily: 'Inter, sans-serif',
            }}
          >
            {userData.tagline || 'Tagline'}
          </div>
        );

      case 'date':
        return (
          <div
            key={placeholder.key}
            style={{
              ...getPlaceholderStyle(placeholder),
              color: 'rgba(255,255,255,0.7)',
              textShadow: '1px 1px 2px rgba(0,0,0,0.5)',
              fontFamily: 'Inter, sans-serif',
            }}
          >
            {new Date().toLocaleDateString()}
          </div>
        );

      default:
        return null;
    }
  };

  return (
    <div style={containerStyle} className="shadow-xl">
      {/* 3D Effect Layer */}
      {template.is3D && (
        <div 
          className="absolute inset-0 opacity-20"
          style={{
            background: 'linear-gradient(135deg, rgba(255,255,255,0.3) 0%, transparent 50%, rgba(0,0,0,0.1) 100%)',
            transform: 'translateZ(10px)',
          }}
        />
      )}
      
      {/* Render all placeholders */}
      {template.placeholders?.map(renderPlaceholder)}
      
      {/* Additional 3D shadow effect */}
      {template.is3D && (
        <div 
          className="absolute inset-0 pointer-events-none"
          style={{
            boxShadow: 'inset 0 0 50px rgba(255,255,255,0.1), 0 20px 40px rgba(0,0,0,0.3)',
          }}
        />
      )}
    </div>
  );
};

export default TemplateRenderer;'''

with open(f"{base_dir}/src/components/TemplateRenderer.js", "w") as f:
    f.write(template_renderer)

print("✓ Created TemplateRenderer component")