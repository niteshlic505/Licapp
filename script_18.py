# Create utility functions
template_utils = '''// Template utility functions

export const loadTemplate = async (templateId) => {
  try {
    const response = await fetch(`/templates/${templateId}.json`);
    if (!response.ok) {
      throw new Error(`Failed to load template: ${templateId}`);
    }
    return await response.json();
  } catch (error) {
    console.error('Error loading template:', error);
    return null;
  }
};

export const validateTemplate = (template) => {
  const required = ['id', 'title', 'aspect', 'placeholders', 'styles'];
  return required.every(field => template.hasOwnProperty(field));
};

export const getTemplateDimensions = (aspectString) => {
  const [width, height] = aspectString.split('x').map(Number);
  return { width, height };
};

export const calculateScale = (template, maxWidth = 400, maxHeight = 400) => {
  const { width, height } = getTemplateDimensions(template.aspect);
  const scaleX = maxWidth / width;
  const scaleY = maxHeight / height;
  return Math.min(scaleX, scaleY, 1);
};

export const replacePlaceholders = (template, userData) => {
  const placeholderMap = {
    '{{photo}}': userData.photo || '',
    '{{name}}': userData.name || 'Your Name',
    '{{logo}}': '/lg.png',
    '{{plan}}': userData.plan || 'Insurance Plan',
    '{{tagline}}': userData.tagline || 'Your Tagline',
    '{{date}}': new Date().toLocaleDateString()
  };

  return template.placeholders.map(placeholder => ({
    ...placeholder,
    value: placeholderMap[`{{${placeholder.key}}}`] || placeholder.key
  }));
};

export const generateImageFromCanvas = async (element, options = {}) => {
  const { format = 'png', quality = 0.9, scale = 2 } = options;
  
  try {
    const html2canvas = await import('html2canvas');
    const canvas = await html2canvas.default(element, {
      scale,
      backgroundColor: 'transparent',
      useCORS: true,
      allowTaint: true,
      logging: false,
      ...options
    });

    return canvas.toDataURL(`image/${format}`, quality);
  } catch (error) {
    console.error('Error generating image:', error);
    throw error;
  }
};

export const downloadImage = (dataUrl, filename) => {
  const link = document.createElement('a');
  link.download = filename;
  link.href = dataUrl;
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
};

export const shareImage = async (dataUrl, title = 'LIC Template') => {
  if (navigator.share && navigator.canShare) {
    try {
      const blob = await fetch(dataUrl).then(r => r.blob());
      const file = new File([blob], 'lic-template.png', { type: blob.type });
      
      await navigator.share({
        title,
        text: 'Check out my LIC template!',
        files: [file]
      });
    } catch (error) {
      console.error('Error sharing:', error);
      // Fallback to copying text
      fallbackShare(title);
    }
  } else {
    fallbackShare(title);
  }
};

const fallbackShare = (title) => {
  const text = `${title} - Created with LIC Template Generator`;
  if (navigator.clipboard) {
    navigator.clipboard.writeText(text);
    alert('Template info copied to clipboard!');
  }
};

// Image optimization utilities
export const resizeImage = (file, maxWidth = 1080, maxHeight = 1080, quality = 0.8) => {
  return new Promise((resolve) => {
    const canvas = document.createElement('canvas');
    const ctx = canvas.getContext('2d');
    const img = new Image();

    img.onload = () => {
      const { width, height } = img;
      const ratio = Math.min(maxWidth / width, maxHeight / height);
      
      canvas.width = width * ratio;
      canvas.height = height * ratio;
      
      ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
      canvas.toBlob(resolve, 'image/jpeg', quality);
    };

    img.src = URL.createObjectURL(file);
  });
};

export const getImageDataUrl = (file) => {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = (e) => resolve(e.target.result);
    reader.onerror = reject;
    reader.readAsDataURL(file);
  });
};

// Template categorization
export const getTemplateCategories = (templates) => {
  const categories = new Set(['all']);
  templates.forEach(template => {
    if (template.category) {
      categories.add(template.category);
    }
  });
  return Array.from(categories);
};

export const filterTemplatesByCategory = (templates, category) => {
  if (category === 'all') return templates;
  return templates.filter(template => template.category === category);
};

export const searchTemplates = (templates, query) => {
  const lowercaseQuery = query.toLowerCase();
  return templates.filter(template => 
    template.title.toLowerCase().includes(lowercaseQuery) ||
    template.category?.toLowerCase().includes(lowercaseQuery) ||
    template.id.toLowerCase().includes(lowercaseQuery)
  );
};'''

with open(f"{base_dir}/src/utils/templateUtils.js", "w") as f:
    f.write(template_utils)

print("✓ Created template utilities")