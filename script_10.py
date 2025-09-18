# Create Header component
header_component = '''import React from 'react';
import { motion } from 'framer-motion';

const Header = () => {
  return (
    <motion.header 
      className="bg-white shadow-sm border-b border-gray-200"
      initial={{ y: -50, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      transition={{ duration: 0.6 }}
    >
      <div className="container mx-auto px-4 py-4 max-w-7xl">
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <motion.img
              src="/lg.png"
              alt="LIC Logo"
              className="h-12 w-12 object-contain"
              whileHover={{ scale: 1.1 }}
              transition={{ type: "spring", stiffness: 400, damping: 10 }}
            />
            <div>
              <h2 className="text-xl font-bold text-lic-blue">LIC Templates</h2>
              <p className="text-sm text-gray-600">Agent Marketing Tools</p>
            </div>
          </div>
          <div className="text-right">
            <p className="text-sm font-medium text-lic-blue">Life Insurance Corporation</p>
            <p className="text-xs text-gray-500">of India</p>
          </div>
        </div>
      </div>
    </motion.header>
  );
};

export default Header;'''

with open(f"{base_dir}/src/components/Header.js", "w") as f:
    f.write(header_component)

print("✓ Created Header component")