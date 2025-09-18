# Create test file for TemplateEngine
template_test = '''import { render, screen } from '@testing-library/react';
import { replacePlaceholders, validateTemplate, getTemplateDimensions } from '../utils/templateUtils';

describe('TemplateEngine', () => {
  const mockTemplate = {
    id: 'test-template',
    title: 'Test Template',
    aspect: '1080x1350',
    placeholders: [
      { key: 'name', x: 100, y: 100, fontSize: 32 },
      { key: 'photo', x: 200, y: 200, w: 300, h: 300 },
      { key: 'logo', x: 50, y: 50, w: 100, h: 100 }
    ],
    styles: {
      bgGradient: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
      borderRadius: 20
    }
  };

  const mockUserData = {
    name: 'John Doe',
    photo: 'data:image/jpeg;base64,test',
    plan: 'Term Life Insurance',
    tagline: 'Secure Your Future'
  };

  test('validates template structure correctly', () => {
    expect(validateTemplate(mockTemplate)).toBe(true);
    
    const invalidTemplate = { id: 'test' };
    expect(validateTemplate(invalidTemplate)).toBe(false);
  });

  test('extracts template dimensions correctly', () => {
    const dimensions = getTemplateDimensions('1080x1350');
    expect(dimensions).toEqual({ width: 1080, height: 1350 });
  });

  test('replaces placeholders with user data', () => {
    const placeholders = replacePlaceholders(mockTemplate, mockUserData);
    
    const namePlaceholder = placeholders.find(p => p.key === 'name');
    expect(namePlaceholder.value).toBe('John Doe');
    
    const photoPlaceholder = placeholders.find(p => p.key === 'photo');
    expect(photoPlaceholder.value).toBe('data:image/jpeg;base64,test');
    
    const logoPlaceholder = placeholders.find(p => p.key === 'logo');
    expect(logoPlaceholder.value).toBe('/lg.png');
  });

  test('handles missing user data gracefully', () => {
    const emptyUserData = {};
    const placeholders = replacePlaceholders(mockTemplate, emptyUserData);
    
    const namePlaceholder = placeholders.find(p => p.key === 'name');
    expect(namePlaceholder.value).toBe('Your Name');
  });
});

describe('Template Categories', () => {
  const mockTemplates = [
    { id: '1', category: 'professional' },
    { id: '2', category: 'festive' },
    { id: '3', category: 'professional' }
  ];

  test('extracts unique categories', () => {
    const { getTemplateCategories } = require('../utils/templateUtils');
    const categories = getTemplateCategories(mockTemplates);
    expect(categories).toContain('all');
    expect(categories).toContain('professional');
    expect(categories).toContain('festive');
    expect(categories.length).toBe(3);
  });
});'''

with open(f"{base_dir}/src/utils/templateUtils.test.js", "w") as f:
    f.write(template_test)

print("✓ Created template tests")