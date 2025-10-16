import React, { useState, useMemo, useContext } from 'react';
import { motion } from 'framer-motion';
import { AppContext } from '../context/AppContext';
import MoleculeCard from '../components/MoleculeCard';
import { Skeleton } from '@/components/ui/skeleton';

const Molecules = () => {
  const { molecules, isLoading } = useContext(AppContext);
  const [filter, setFilter] = useState('all');

  const filteredMolecules = useMemo(() => {
    switch (filter) {
      case 'top':
        return [...molecules].sort((a, b) => b.admetScore - a.admetScore);
      case 'admet':
        return molecules.filter(m => m.admetScore > 0.8);
      default:
        return molecules;
    }
  }, [molecules, filter]);

  const FilterButton = ({ value, label }) => (
    <button 
      onClick={() => setFilter(value)}
      className={`px-4 py-2 text-sm font-medium rounded-lg transition-colors ${
        filter === value ? 'text-white bg-primary' : 'text-muted-foreground bg-muted hover:bg-muted/80'
      }`}>
      {label}
    </button>
  );

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
    >
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold">Molecule Generation</h1>
        <button className="px-4 py-2.5 text-sm font-semibold text-white bg-secondary rounded-lg shadow-md hover:bg-secondary/90 transition-colors">
            Generate New Molecules
        </button>
      </div>
      <div className="flex space-x-2 mb-6">
        <FilterButton value="all" label="All Molecules" />
        <FilterButton value="top" label="Top Scoring" />
        <FilterButton value="admet" label="ADMET Passed" />
      </div>
      
      {isLoading ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
            {[...Array(8)].map((_, i) => <Skeleton key={i} className="h-72 rounded-2xl" />)}
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
            {filteredMolecules.map((mol) => (
                <MoleculeCard key={mol.id} molecule={mol} />
            ))}
        </div>
      )}
    </motion.div>
  );
};

export default Molecules;
