# Create ExportModal component
export_modal = '''import React, { useState, useRef, useCallback } from 'react';
import { motion } from 'framer-motion';
import html2canvas from 'html2canvas';
import TemplateRenderer from './TemplateRenderer';

const ExportModal = ({ template, userData, onClose, onGenerated }) => {
  const [isGenerating, setIsGenerating] = useState(false);
  const [exportFormat, setExportFormat] = useState('png');
  const [quality, setQuality] = useState('high');
  const canvasRef = useRef();

  const qualitySettings = {
    high: { scale: 2, format: 'png' },
    medium: { scale: 1.5, format: 'webp' },
    low: { scale: 1, format: 'webp' }
  };

  const generateImage = useCallback(async () => {
    if (!canvasRef.current) return;

    setIsGenerating(true);
    try {
      const settings = qualitySettings[quality];
      const canvas = await html2canvas(canvasRef.current, {
        scale: settings.scale,
        backgroundColor: 'transparent',
        useCORS: true,
        allowTaint: true,
        logging: false,
        width: canvasRef.current.offsetWidth,
        height: canvasRef.current.offsetHeight,
      });

      // Convert to desired format
      const imageUrl = canvas.toDataURL(`image/${exportFormat}`, 0.9);
      onGenerated(imageUrl);

      // Auto-download
      const link = document.createElement('a');
      link.download = `lic-template-${template.id}-${Date.now()}.${exportFormat}`;
      link.href = imageUrl;
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);

    } catch (error) {
      console.error('Error generating image:', error);
      alert('Error generating image. Please try again.');
    } finally {
      setIsGenerating(false);
    }
  }, [template.id, exportFormat, quality, onGenerated]);

  const [width, height] = template.aspect.split('x').map(Number);
  const maxDisplayWidth = 400;
  const scale = Math.min(maxDisplayWidth / width, maxDisplayWidth / height);

  return (
    <motion.div
      className="fixed inset-0 bg-black/70 backdrop-blur-sm z-[60] flex items-center justify-center p-4"
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      onClick={onClose}
    >
      <motion.div
        className="bg-white rounded-xl shadow-2xl max-w-2xl w-full max-h-[90vh] overflow-hidden"
        initial={{ scale: 0.9, opacity: 0 }}
        animate={{ scale: 1, opacity: 1 }}
        onClick={(e) => e.stopPropagation()}
      >
        {/* Header */}
        <div className="border-b border-gray-200 p-4 md:p-6">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="text-xl font-bold text-gray-900">Export Template</h2>
              <p className="text-gray-500 mt-1">Generate and download your template</p>
            </div>
            <button
              onClick={onClose}
              className="p-2 hover:bg-gray-100 rounded-full transition-colors"
            >
              <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>
          </div>
        </div>

        <div className="p-4 md:p-6 space-y-6">
          {/* Preview */}
          <div className="text-center">
            <div className="inline-block p-4 bg-gray-50 rounded-lg">
              <div ref={canvasRef}>
                <TemplateRenderer
                  template={template}
                  userData={userData}
                  scale={scale}
                />
              </div>
            </div>
          </div>

          {/* Export Options */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {/* Format Selection */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Format
              </label>
              <select
                value={exportFormat}
                onChange={(e) => setExportFormat(e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-lic-blue focus:border-transparent"
              >
                <option value="png">PNG (High Quality)</option>
                <option value="webp">WebP (Smaller Size)</option>
                <option value="jpeg">JPEG (Smallest Size)</option>
              </select>
            </div>

            {/* Quality Selection */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Quality
              </label>
              <select
                value={quality}
                onChange={(e) => setQuality(e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-lic-blue focus:border-transparent"
              >
                <option value="high">High (2x Scale)</option>
                <option value="medium">Medium (1.5x Scale)</option>
                <option value="low">Low (1x Scale)</option>
              </select>
            </div>
          </div>

          {/* Template Info */}
          <div className="bg-gray-50 rounded-lg p-4">
            <div className="grid grid-cols-2 gap-4 text-sm">
              <div>
                <span className="text-gray-500">Dimensions:</span>
                <span className="ml-2 font-medium">{template.aspect}</span>
              </div>
              <div>
                <span className="text-gray-500">Style:</span>
                <span className="ml-2 font-medium">{template.is3D ? '3D' : '2D'}</span>
              </div>
            </div>
          </div>

          {/* Action Buttons */}
          <div className="flex flex-col sm:flex-row gap-3">
            <motion.button
              onClick={generateImage}
              disabled={isGenerating}
              className="flex-1 px-6 py-3 bg-gradient-to-r from-green-500 to-green-600 text-white rounded-lg font-medium hover:from-green-600 hover:to-green-700 disabled:opacity-50 disabled:cursor-not-allowed transition-all flex items-center justify-center"
              whileHover={{ scale: isGenerating ? 1 : 1.02 }}
              whileTap={{ scale: isGenerating ? 1 : 0.98 }}
            >
              {isGenerating ? (
                <>
                  <svg className="animate-spin -ml-1 mr-3 h-5 w-5 text-white" fill="none" viewBox="0 0 24 24">
                    <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                    <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                  </svg>
                  Generating...
                </>
              ) : (
                <>
                  <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                  </svg>
                  Download Template
                </>
              )}
            </motion.button>
            <motion.button
              onClick={onClose}
              className="px-6 py-3 bg-gray-100 text-gray-700 rounded-lg font-medium hover:bg-gray-200 transition-colors"
              whileHover={{ scale: 1.02 }}
              whileTap={{ scale: 0.98 }}
            >
              Cancel
            </motion.button>
          </div>
        </div>
      </motion.div>
    </motion.div>
  );
};

export default ExportModal;'''

with open(f"{base_dir}/src/components/ExportModal.js", "w") as f:
    f.write(export_modal)

print("✓ Created ExportModal component")