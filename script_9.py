# Create Template Context
template_context = '''import React, { createContext, useContext, useState, useCallback } from 'react';

const TemplateContext = createContext();

export const useTemplate = () => {
  const context = useContext(TemplateContext);
  if (!context) {
    throw new Error('useTemplate must be used within a TemplateProvider');
  }
  return context;
};

export const TemplateProvider = ({ children }) => {
  const [selectedTemplate, setSelectedTemplate] = useState(null);
  const [userPhoto, setUserPhoto] = useState(null);
  const [userName, setUserName] = useState('');
  const [userPlan, setUserPlan] = useState('Term Life Insurance');
  const [userTagline, setUserTagline] = useState('Secure Your Future Today');
  const [isGenerating, setIsGenerating] = useState(false);
  const [templates, setTemplates] = useState([]);

  const resetForm = useCallback(() => {
    setSelectedTemplate(null);
    setUserPhoto(null);
    setUserName('');
    setUserPlan('Term Life Insurance');
    setUserTagline('Secure Your Future Today');
  }, []);

  const updateUserData = useCallback((data) => {
    if (data.name !== undefined) setUserName(data.name);
    if (data.plan !== undefined) setUserPlan(data.plan);
    if (data.tagline !== undefined) setUserTagline(data.tagline);
    if (data.photo !== undefined) setUserPhoto(data.photo);
  }, []);

  const value = {
    selectedTemplate,
    setSelectedTemplate,
    userPhoto,
    setUserPhoto,
    userName,
    setUserName,
    userPlan,
    setUserPlan,
    userTagline,
    setUserTagline,
    isGenerating,
    setIsGenerating,
    templates,
    setTemplates,
    resetForm,
    updateUserData
  };

  return (
    <TemplateContext.Provider value={value}>
      {children}
    </TemplateContext.Provider>
  );
};'''

# Create the context directory first
os.makedirs(f"{base_dir}/src/context", exist_ok=True)

with open(f"{base_dir}/src/context/TemplateContext.js", "w") as f:
    f.write(template_context)

print("✓ Created Template Context")