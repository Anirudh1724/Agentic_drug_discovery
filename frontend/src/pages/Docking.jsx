import React from 'react';
import { motion } from 'framer-motion';

const Docking = () => {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
      className="grid lg:grid-cols-3 gap-6"
    >
        <div className="lg:col-span-2 bg-card p-6 rounded-2xl shadow-sm">
            <h1 className="text-3xl font-bold mb-6">Molecular Docking</h1>
            <div className="w-full h-[600px] bg-muted rounded-lg flex items-center justify-center">
                <p className="text-muted-foreground">3D Molecule Viewer (NGL) Placeholder</p>
            </div>
        </div>
        <div className="lg:col-span-1 bg-card p-6 rounded-2xl shadow-sm">
            <h2 className="text-xl font-semibold mb-4">Docking Results</h2>
            <div className="w-full h-64 bg-muted rounded-lg flex items-center justify-center mb-4">
                <p className="text-muted-foreground">Docking Score Distribution Chart</p>
            </div>
            <div className="w-full h-96 bg-muted rounded-lg flex items-center justify-center">
                <p className="text-muted-foreground">Docking Results Table</p>
            </div>
        </div>
    </motion.div>
  );
};

export default Docking;
