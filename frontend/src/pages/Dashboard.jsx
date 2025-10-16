import { useState } from 'react';
import PipelineControl from '../components/PipelineControl';
import TargetTable from '../components/TargetTable';
import MoleculeCard from '../components/MoleculeCard';

const Dashboard = () => {
  const [results, setResults] = useState(null);

  return (
    <div className="space-y-8">
      <h1 className="text-3xl font-bold">Drug Discovery Dashboard</h1>
      <PipelineControl setResults={setResults} />

      {results && (
        <div>
          <h2 className="text-2xl font-bold mb-4">Pipeline Results</h2>
          <div className="space-y-6">
            <div>
              <h3 className="text-xl font-semibold mb-2">Ranked Targets</h3>
              <TargetTable targets={results.targets} />
            </div>
            <div>
              <h3 className="text-xl font-semibold mb-2">Top Molecules</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                {Object.entries(results.molecules).map(([target, molecules]) => (
                  <div key={target}>
                    <h4 className="text-lg font-medium mb-2">Molecules for {target}</h4>
                    {molecules.map((molecule, index) => (
                      <MoleculeCard key={index} molecule={molecule} />
                    ))}
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default Dashboard;