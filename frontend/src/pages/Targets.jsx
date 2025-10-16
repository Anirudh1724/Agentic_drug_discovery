import React, { useContext } from 'react';
import { motion } from 'framer-motion';
import { AppContext } from '../context/AppContext';
import TargetTable from '../components/TargetTable';
import { Skeleton } from '@/components/ui/skeleton';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ScatterChart, Scatter, ZAxis } from 'recharts';

const Targets = () => {
  const { targets, isLoading } = useContext(AppContext);

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
    >
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold">Target Identification</h1>
        <button className="px-4 py-2.5 text-sm font-semibold text-white bg-primary rounded-lg shadow-md hover:bg-primary/90 transition-colors">
          Analyze New Targets
        </button>
      </div>
      <div className="space-y-6">
        {isLoading ? (
          <div className="rounded-2xl border bg-card text-card-foreground shadow-sm p-6 space-y-4">
            <Skeleton className="h-8 w-1/4" />
            <Skeleton className="h-12 w-full" />
            <Skeleton className="h-12 w-full" />
            <Skeleton className="h-12 w-full" />
          </div>
        ) : (
          <TargetTable targets={targets} />
        )}
        <div className="grid md:grid-cols-2 gap-6">
          <div className="bg-card p-6 rounded-2xl shadow-sm">
              <h2 className="text-xl font-semibold mb-4">Combined Score Distribution</h2>
              <ResponsiveContainer width="100%" height={320}>
                <BarChart data={targets}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="gene" />
                  <YAxis />
                  <Tooltip contentStyle={{ backgroundColor: 'hsl(var(--background))', border: '1px solid hsl(var(--border))' }} />
                  <Legend />
                  <Bar dataKey="score" fill="hsl(var(--primary))" />
                </BarChart>
              </ResponsiveContainer>
          </div>
          <div className="bg-card p-6 rounded-2xl shadow-sm">
              <h2 className="text-xl font-semibold mb-4">Mutation Freq. vs. Log Fold Change (PCA simulation)</h2>
              <ResponsiveContainer width="100%" height={320}>
                <ScatterChart>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis type="number" dataKey="logFoldChange" name="Log Fold Change" />
                    <YAxis type="number" dataKey="mutationFreq" name="Mutation Freq" tickFormatter={(val) => val.replace('%','')} />
                    <ZAxis type="string" dataKey="gene" name="Gene" />
                    <Tooltip cursor={{ strokeDasharray: '3 3' }} contentStyle={{ backgroundColor: 'hsl(var(--background))', border: '1px solid hsl(var(--border))' }} />
                    <Scatter name="Targets" data={targets.map(t => ({...t, mutationFreq: parseFloat(t.mutationFreq)}))} fill="hsl(var(--primary))" />
                </ScatterChart>
              </ResponsiveContainer>
          </div>
        </div>
      </div>
    </motion.div>
  );
};

export default Targets;
