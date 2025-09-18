# Create TemplateGallery component
template_gallery = '''import React, { useState, useEffect, useCallback } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import TemplateCard from './TemplateCard';
import TemplateEditor from './TemplateEditor';
import { useTemplate } from '../context/TemplateContext';

const TemplateGallery = () => {
  const { templates, setTemplates, selectedTemplate } = useTemplate();
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState('all');

  // Load templates from JSON files
  const loadTemplates = useCallback(async () => {
    try {
      const templateIds = [
        'festive-diwali-01',
        'professional-blue-01',
        'whatsapp-status-01',
        'golden-premium-3d',
        'corporate-modern',
        'festive-holi-3d',
        'instagram-post',
        'elegant-purple-3d',
        'facebook-cover',
        'luxury-gold-3d'
      ];

      const loadedTemplates = await Promise.all(
        templateIds.map(async (id) => {
          try {
            const response = await fetch(`/templates/${id}.json`);
            if (!response.ok) throw new Error(`Failed to load ${id}`);
            return await response.json();
          } catch (error) {
            console.warn(`Failed to load template ${id}:`, error);
            return null;
          }
        })
      );

      const validTemplates = loadedTemplates.filter(Boolean);
      setTemplates(validTemplates);
    } catch (error) {
      console.error('Error loading templates:', error);
      // Fallback templates if JSON loading fails
      setTemplates([
        {
          id: 'fallback-1',
          title: 'Professional Card',
          category: 'professional',
          aspect: '1080x1350',
          is3D: true,
          placeholders: [
            { key: 'photo', x: 120, y: 200, w: 360, h: 360, shape: 'circle' },
            { key: 'name', x: 520, y: 220, fontSize: 32, fontWeight: 'bold' },
            { key: 'logo', x: 50, y: 50, w: 120, h: 120 }
          ],
          styles: {
            bgGradient: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
            shadow: 'deep',
            perspective: 12,
            borderRadius: 20
          }
        }
      ]);
    } finally {
      setLoading(false);
    }
  }, [setTemplates]);

  useEffect(() => {
    loadTemplates();
  }, [loadTemplates]);

  const categories = ['all', 'professional', 'festive', 'social', 'luxury', 'elegant', 'corporate'];
  
  const filteredTemplates = filter === 'all' 
    ? templates 
    : templates.filter(template => template.category === filter);

  if (loading) {
    return (
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
        {Array.from({ length: 8 }).map((_, i) => (
          <div key={i} className="aspect-[3/4] bg-gray-200 rounded-lg loading-skeleton"></div>
        ))}
      </div>
    );
  }

  return (
    <>
      <div className="mb-8">
        <motion.div 
          className="flex flex-wrap justify-center gap-2 mb-6"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
        >
          {categories.map((category) => (
            <motion.button
              key={category}
              className={`px-4 py-2 rounded-full text-sm font-medium transition-all duration-200 ${
                filter === category
                  ? 'bg-lic-blue text-white shadow-lg'
                  : 'bg-white text-gray-600 hover:bg-gray-50 border border-gray-200'
              }`}
              onClick={() => setFilter(category)}
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
            >
              {category === 'all' ? 'All Templates' : category.charAt(0).toUpperCase() + category.slice(1)}
            </motion.button>
          ))}
        </motion.div>

        <motion.div 
          className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.4 }}
        >
          <AnimatePresence mode="popLayout">
            {filteredTemplates.map((template, index) => (
              <motion.div
                key={template.id}
                layout
                initial={{ opacity: 0, scale: 0.8 }}
                animate={{ opacity: 1, scale: 1 }}
                exit={{ opacity: 0, scale: 0.8 }}
                transition={{ 
                  duration: 0.4,
                  delay: index * 0.1,
                  type: "spring",
                  stiffness: 100
                }}
              >
                <TemplateCard template={template} />
              </motion.div>
            ))}
          </AnimatePresence>
        </motion.div>

        {filteredTemplates.length === 0 && (
          <motion.div 
            className="text-center py-12"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
          >
            <p className="text-gray-500 text-lg">No templates found for this category.</p>
          </motion.div>
        )}
      </div>

      <AnimatePresence>
        {selectedTemplate && <TemplateEditor />}
      </AnimatePresence>
    </>
  );
};

export default TemplateGallery;'''

with open(f"{base_dir}/src/components/TemplateGallery.js", "w") as f:
    f.write(template_gallery)

print("✓ Created TemplateGallery component")