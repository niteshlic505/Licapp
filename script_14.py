# Continue creating TemplateEditor component (Part 2)
template_editor_part2 = '''
            {/* Insurance Plan Select */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Insurance Plan
              </label>
              <select
                value={userPlan}
                onChange={(e) => setUserPlan(e.target.value)}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-lic-blue focus:border-transparent transition-all"
              >
                {commonPlans.map(plan => (
                  <option key={plan} value={plan}>{plan}</option>
                ))}
              </select>
            </div>

            {/* Tagline Select */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Tagline
              </label>
              <select
                value={userTagline}
                onChange={(e) => setUserTagline(e.target.value)}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-lic-blue focus:border-transparent transition-all"
              >
                {commonTaglines.map(tagline => (
                  <option key={tagline} value={tagline}>{tagline}</option>
                ))}
              </select>
            </div>

            {/* Custom Tagline Input */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Or Enter Custom Tagline
              </label>
              <input
                type="text"
                value={userTagline}
                onChange={(e) => setUserTagline(e.target.value)}
                placeholder="Enter custom tagline"
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-lic-blue focus:border-transparent transition-all"
              />
            </div>

            {/* Action Buttons */}
            <div className="flex flex-col sm:flex-row gap-3 pt-4">
              <motion.button
                onClick={handleGenerate}
                disabled={!userName.trim()}
                className="flex-1 px-6 py-3 bg-gradient-to-r from-lic-blue to-blue-600 text-white rounded-lg font-medium hover:from-blue-700 hover:to-blue-800 disabled:opacity-50 disabled:cursor-not-allowed transition-all"
                whileHover={{ scale: 1.02 }}
                whileTap={{ scale: 0.98 }}
              >
                Generate Template
              </motion.button>
              <motion.button
                onClick={handleClose}
                className="px-6 py-3 bg-gray-100 text-gray-700 rounded-lg font-medium hover:bg-gray-200 transition-colors"
                whileHover={{ scale: 1.02 }}
                whileTap={{ scale: 0.98 }}
              >
                Cancel
              </motion.button>
            </div>
          </div>

          {/* Preview Panel */}
          <div className="w-full lg:w-1/2 bg-gray-50 p-4 md:p-6 flex items-center justify-center">
            <div className="max-w-xs w-full">
              <h3 className="text-lg font-medium text-gray-900 mb-4 text-center">Preview</h3>
              <div className="bg-white rounded-lg shadow-lg p-4">
                <TemplateRenderer 
                  template={selectedTemplate}
                  userData={{
                    name: userName || 'Your Name',
                    photo: userPhoto,
                    plan: userPlan,
                    tagline: userTagline
                  }}
                  scale={0.3}
                />
              </div>
              {generatedImage && (
                <div className="mt-4">
                  <ShareButtons imageUrl={generatedImage} />
                </div>
              )}
            </div>
          </div>
        </div>
      </motion.div>

      {/* Export Modal */}
      <AnimatePresence>
        {showExportModal && (
          <ExportModal
            template={selectedTemplate}
            userData={{
              name: userName,
              photo: userPhoto,
              plan: userPlan,
              tagline: userTagline
            }}
            onClose={() => setShowExportModal(false)}
            onGenerated={(imageUrl) => {
              setGeneratedImage(imageUrl);
              setShowExportModal(false);
            }}
          />
        )}
      </AnimatePresence>
    </motion.div>
  );
};

export default TemplateEditor;'''

# Append to the existing file
with open(f"{base_dir}/src/components/TemplateEditor.js", "a") as f:
    f.write(template_editor_part2)

print("✓ Completed TemplateEditor component")