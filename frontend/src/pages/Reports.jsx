import React from 'react';
import { motion } from 'framer-motion';

const Reports = () => {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
      className="grid lg:grid-cols-3 gap-6"
    >
        <div className="lg:col-span-2 bg-card p-6 rounded-2xl shadow-sm">
            <h1 className="text-3xl font-bold mb-6">Generated Reports</h1>
            <div className="w-full h-[700px] bg-muted rounded-lg flex items-center justify-center">
                <p className="text-muted-foreground">Report Viewer Placeholder</p>
            </div>
        </div>
        <div className="lg:col-span-1 bg-card p-6 rounded-2xl shadow-sm">
            <h2 className="text-xl font-semibold mb-4">Explain Results</h2>
            <div className="w-full h-96 bg-muted rounded-lg p-4 text-sm text-muted-foreground">
                <p className='font-bold text-foreground mb-2'>Explanation for GENE_33:</p>
                <p>GENE_33 presents a highly compelling opportunity as a drug target due to its exceptional performance across several critical metrics. With an impressive TargetScore of 0.87, it indicates a strong potential for therapeutic intervention...</p>
            </div>
        </div>
    </motion.div>
  );
};

export default Reports;
