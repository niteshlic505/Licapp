# Create TemplateEditor component (Part 1)
template_editor_part1 = '''import React, { useState, useRef, useCallback } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { useTemplate } from '../context/TemplateContext';
import TemplateRenderer from './TemplateRenderer';
import ShareButtons from './ShareButtons';
import ExportModal from './ExportModal';

const TemplateEditor = () => {
  const {
    selectedTemplate,
    setSelectedTemplate,
    userPhoto,
    setUserPhoto,
    userName,
    setUserName,
    userPlan,
    setUserPlan,
    userTagline,
    setUserTagline
  } = useTemplate();

  const [showExportModal, setShowExportModal] = useState(false);
  const [generatedImage, setGeneratedImage] = useState(null);
  const fileInputRef = useRef();

  const handlePhotoUpload = useCallback((event) => {
    const file = event.target.files[0];
    if (file && file.type.startsWith('image/')) {
      const reader = new FileReader();
      reader.onload = (e) => {
        setUserPhoto(e.target.result);
      };
      reader.readAsDataURL(file);
    }
  }, [setUserPhoto]);

  const handleClose = () => {
    setSelectedTemplate(null);
    setGeneratedImage(null);
  };

  const handleGenerate = () => {
    if (!userName.trim()) {
      alert('Please enter your name');
      return;
    }
    setShowExportModal(true);
  };

  const commonPlans = [
    'Term Life Insurance',
    'Whole Life Insurance',
    'Endowment Plan',
    'ULIP',
    'Money Back Policy',
    'Pension Plan',
    'Child Insurance Plan',
    'Health Insurance'
  ];

  const commonTaglines = [
    'Secure Your Future Today',
    'Your Trust, Our Commitment',
    'Protection You Can Count On',
    'Building Dreams, Securing Lives',
    'Your Financial Partner for Life',
    'Trusted Since 1956',
    'Life Insurance Simplified',
    'Your Family\'s Financial Security'
  ];

  if (!selectedTemplate) return null;

  return (
    <motion.div
      className="fixed inset-0 bg-black/50 backdrop-blur-sm z-50 flex items-center justify-center p-4"
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
      onClick={handleClose}
    >
      <motion.div
        className="bg-white rounded-xl shadow-2xl max-w-6xl w-full max-h-[90vh] overflow-hidden"
        initial={{ scale: 0.9, opacity: 0, y: 50 }}
        animate={{ scale: 1, opacity: 1, y: 0 }}
        exit={{ scale: 0.9, opacity: 0, y: 50 }}
        onClick={(e) => e.stopPropagation()}
      >
        {/* Header */}
        <div className="border-b border-gray-200 p-4 md:p-6">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="text-xl md:text-2xl font-bold text-gray-900">
                {selectedTemplate.title}
              </h2>
              <p className="text-gray-500 mt-1">Customize your template</p>
            </div>
            <button
              onClick={handleClose}
              className="p-2 hover:bg-gray-100 rounded-full transition-colors"
            >
              <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>
          </div>
        </div>

        {/* Content */}
        <div className="flex flex-col lg:flex-row max-h-[calc(90vh-100px)]">
          {/* Form Panel */}
          <div className="w-full lg:w-1/2 p-4 md:p-6 space-y-6 overflow-y-auto">
            {/* Photo Upload */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Your Photo
              </label>
              <div className="flex items-center space-x-4">
                {userPhoto ? (
                  <div className="relative">
                    <img
                      src={userPhoto}
                      alt="Preview"
                      className="w-16 h-16 rounded-full object-cover border-2 border-gray-200"
                    />
                    <button
                      onClick={() => setUserPhoto(null)}
                      className="absolute -top-2 -right-2 bg-red-500 text-white rounded-full w-6 h-6 flex items-center justify-center text-xs hover:bg-red-600"
                    >
                      ×
                    </button>
                  </div>
                ) : (
                  <div className="w-16 h-16 rounded-full bg-gray-100 border-2 border-dashed border-gray-300 flex items-center justify-center">
                    <svg className="w-6 h-6 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                    </svg>
                  </div>
                )}
                <div className="flex-1">
                  <input
                    ref={fileInputRef}
                    type="file"
                    accept="image/*"
                    onChange={handlePhotoUpload}
                    className="hidden"
                  />
                  <button
                    onClick={() => fileInputRef.current?.click()}
                    className="w-full px-4 py-2 bg-lic-blue text-white rounded-lg hover:bg-blue-700 transition-colors font-medium"
                  >
                    {userPhoto ? 'Change Photo' : 'Upload Photo'}
                  </button>
                  <p className="text-xs text-gray-500 mt-1">JPG, PNG up to 10MB</p>
                </div>
              </div>
            </div>

            {/* Name Input */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Your Name *
              </label>
              <input
                type="text"
                value={userName}
                onChange={(e) => setUserName(e.target.value)}
                placeholder="Enter your full name"
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-lic-blue focus:border-transparent transition-all"
              />
            </div>'''

with open(f"{base_dir}/src/components/TemplateEditor.js", "w") as f:
    f.write(template_editor_part1)

print("✓ Created TemplateEditor component (Part 1)")