# Create main React App component
app_js = '''import React from 'react';
import { motion } from 'framer-motion';
import TemplateGallery from './components/TemplateGallery';
import Header from './components/Header';
import './index.css';

function App() {
  return (
    <motion.div 
      className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50"
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      transition={{ duration: 0.5 }}
    >
      <Header />
      <main className="container mx-auto px-4 py-8 max-w-7xl">
        <motion.div
          initial={{ y: 20, opacity: 0 }}
          animate={{ y: 0, opacity: 1 }}
          transition={{ delay: 0.2, duration: 0.6 }}
          className="text-center mb-12"
        >
          <h1 className="text-4xl md:text-5xl font-bold text-gray-900 mb-4">
            LIC Agent Templates
          </h1>
          <p className="text-xl text-gray-600 max-w-2xl mx-auto">
            Create professional marketing materials in seconds. Upload your photo, 
            add your name, and get instant templates ready to share.
          </p>
        </motion.div>
        <TemplateGallery />
      </main>
    </motion.div>
  );
}

export default App;'''

with open(f"{base_dir}/src/App.js", "w") as f:
    f.write(app_js)

# Create index.js
index_js = '''import React from 'react';
import ReactDOM from 'react-dom/client';
import './index.css';
import App from './App';
import { TemplateProvider } from './context/TemplateContext';

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(
  <React.StrictMode>
    <TemplateProvider>
      <App />
    </TemplateProvider>
  </React.StrictMode>
);'''

with open(f"{base_dir}/src/index.js", "w") as f:
    f.write(index_js)

print("✓ Created main React components")