# Create TemplateCard component
template_card = '''import React from 'react';
import { motion } from 'framer-motion';
import { useTemplate } from '../context/TemplateContext';

const TemplateCard = ({ template }) => {
  const { setSelectedTemplate } = useTemplate();

  const getGradientStyle = (gradient) => {
    return { background: gradient };
  };

  const get3DStyle = (template) => {
    if (!template.is3D) return {};
    
    return {
      transform: 'perspective(1000px) rotateX(5deg) rotateY(5deg)',
      transformStyle: 'preserve-3d',
    };
  };

  return (
    <motion.div
      className="group cursor-pointer"
      whileHover={{ y: -8, scale: 1.02 }}
      whileTap={{ scale: 0.98 }}
      onClick={() => setSelectedTemplate(template)}
    >
      <div className="relative overflow-hidden rounded-lg shadow-lg bg-white">
        {/* Template Preview */}
        <div 
          className="aspect-[3/4] relative"
          style={{
            ...getGradientStyle(template.styles.bgGradient),
            borderRadius: template.styles.borderRadius ? `${template.styles.borderRadius}px` : '0px'
          }}
        >
          {/* 3D Effect Layer */}
          {template.is3D && (
            <div 
              className="absolute inset-0 opacity-30"
              style={get3DStyle(template)}
            >
              <div className="w-full h-full bg-gradient-to-br from-white/20 to-transparent"></div>
            </div>
          )}

          {/* Content Preview */}
          <div className="absolute inset-0 p-4 flex items-center justify-center">
            {/* Logo placeholder */}
            <div className="absolute top-4 left-4 w-8 h-8 bg-white/30 rounded backdrop-blur-sm"></div>
            
            {/* Photo placeholder */}
            <div className="w-20 h-20 bg-white/30 rounded-full backdrop-blur-sm flex items-center justify-center">
              <svg className="w-8 h-8 text-white/70" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M10 9a3 3 0 100-6 3 3 0 000 6zm-7 9a7 7 0 1114 0H3z" clipRule="evenodd" />
              </svg>
            </div>
            
            {/* Name placeholder */}
            <div className="absolute bottom-8 left-1/2 transform -translate-x-1/2">
              <div className="w-32 h-4 bg-white/30 rounded backdrop-blur-sm mb-2"></div>
              <div className="w-24 h-3 bg-white/20 rounded backdrop-blur-sm mx-auto"></div>
            </div>
          </div>

          {/* Hover overlay */}
          <div className="absolute inset-0 bg-black/50 opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex items-center justify-center">
            <div className="text-white text-center">
              <motion.div
                initial={{ scale: 0.8, opacity: 0 }}
                whileHover={{ scale: 1, opacity: 1 }}
                transition={{ duration: 0.2 }}
              >
                <svg className="w-12 h-12 mx-auto mb-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15.232 5.232l3.536 3.536m-2.036-5.036a2.5 2.5 0 113.536 3.536L6.5 21.036H3v-3.572L16.732 3.732z" />
                </svg>
                <p className="font-medium">Customize</p>
              </motion.div>
            </div>
          </div>

          {/* 3D Badge */}
          {template.is3D && (
            <div className="absolute top-2 right-2 bg-gradient-to-r from-purple-500 to-pink-500 text-white text-xs px-2 py-1 rounded-full font-bold shadow-lg">
              3D
            </div>
          )}
        </div>

        {/* Template Info */}
        <div className="p-4">
          <h3 className="font-semibold text-gray-900 mb-1">{template.title}</h3>
          <div className="flex items-center justify-between">
            <span className="text-sm text-gray-500 capitalize">{template.category}</span>
            <span className="text-xs text-gray-400">{template.aspect}</span>
          </div>
        </div>
      </div>
    </motion.div>
  );
};

export default TemplateCard;'''

with open(f"{base_dir}/src/components/TemplateCard.js", "w") as f:
    f.write(template_card)

print("✓ Created TemplateCard component")