import React from 'react';

const MoleculeCard = ({ molecule }) => {
  // In a real app, you might have a context to open a 3D viewer
  // const { openViewer } = useContext(AppContext);

  return (
    <div 
      className="bg-card border border-border rounded-2xl shadow-sm p-4 flex flex-col justify-between hover:shadow-lg transition-shadow duration-300 cursor-pointer"
      // onClick={() => openViewer(molecule)} // This would open a 3D viewer
    >
      <div className="w-full h-40 bg-muted rounded-lg flex items-center justify-center mb-4">
        {/* Using a placeholder for the 2D structure */}
        <img src={`/placeholders/mol${Math.floor(Math.random() * 3) + 1}.svg`} alt={molecule.smiles} className="max-h-full max-w-full"/>
      </div>
      <div>
        <p className="text-sm font-mono truncate" title={molecule.smiles}>{molecule.smiles}</p>
        <div className="flex justify-between items-center mt-2">
          <p className="text-xs text-muted-foreground">Docking Score</p>
          <p className={`text-sm font-bold ${molecule.docking_score < -8 ? 'text-green-500' : 'text-amber-500'}`}>
            {molecule.docking_score.toFixed(2)}
          </p>
        </div>
        <div className="flex justify-between items-center mt-1">
          <p className="text-xs text-muted-foreground">ADMET Score</p>
          <p className={`text-sm font-bold ${molecule.admet.admet_score > 0.8 ? 'text-green-500' : 'text-amber-500'}`}>
            {molecule.admet.admet_score.toFixed(2)}
          </p>
        </div>
      </div>
    </div>
  );
};

export default MoleculeCard;