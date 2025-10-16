import React from 'react';
import { motion } from 'framer-motion';

const Settings = () => {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
    >
      <h1 className="text-3xl font-bold mb-6">Settings</h1>
      <div className="max-w-2xl mx-auto space-y-8">
        <div className="bg-card p-6 rounded-2xl shadow-sm">
          <h2 className="text-xl font-semibold mb-4 border-b pb-2">API Keys</h2>
          <div className="space-y-4">
            <div>
              <label className="block text-sm font-medium mb-1">OpenAI API Key</label>
              <input type="password" value="••••••••••••••••••••" className="w-full p-2 bg-muted rounded-lg" readOnly />
            </div>
            <div>
              <label className="block text-sm font-medium mb-1">cBioPortal API Key</label>
              <input type="password" value="••••••••••••••••••••" className="w-full p-2 bg-muted rounded-lg" readOnly />
            </div>
          </div>
        </div>
        <div className="bg-card p-6 rounded-2xl shadow-sm">
          <h2 className="text-xl font-semibold mb-4 border-b pb-2">Model Parameters</h2>
          <div className="space-y-4">
            <div>
              <label className="block text-sm font-medium mb-1">Number of Generated Molecules</label>
              <input type="number" value="5000" className="w-full p-2 bg-muted rounded-lg" />
            </div>
          </div>
        </div>
      </div>
    </motion.div>
  );
};

export default Settings;
