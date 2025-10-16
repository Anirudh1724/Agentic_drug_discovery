import React from 'react';
import { motion } from 'framer-motion';

const Admet = () => {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
    >
      <h1 className="text-3xl font-bold mb-6">ADMET Analysis</h1>
      <div className="bg-card p-6 rounded-2xl shadow-sm">
        <div className="flex justify-between items-center mb-4">
            <h2 className="text-xl font-semibold">ADMET Score Summary</h2>
            <button className="px-4 py-2 text-sm font-medium text-white bg-primary rounded-lg">Export as PDF</button>
        </div>
        <div className="w-full h-[500px] bg-muted rounded-lg flex items-center justify-center">
            <p className="text-muted-foreground">ADMET Radar Chart Placeholder</p>
        </div>
      </div>
    </motion.div>
  );
};

export default Admet;
