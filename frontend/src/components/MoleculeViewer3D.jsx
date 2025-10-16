import React, { useEffect, useRef } from 'react';

const MoleculeViewer3D = ({ structureData, format }) => {
  const viewerRef = useRef(null);

  useEffect(() => {
    if (viewerRef.current && window.$3Dmol) {
      const viewer = window.$3Dmol.createViewer(viewerRef.current, {
        defaultcolors: window.$3Dmol.rasmolElementColors,
      });

      if (format === 'pdb') {
        viewer.addModel(structureData, 'pdb');
      } else { // default to smiles
        viewer.addModel(structureData, 'smi');
      }

      viewer.setStyle({}, { stick: {} });
      viewer.zoomTo();
      viewer.render();
      viewer.zoom(1.2, 1000); // Zoom in a bit with animation
    } else {
        // Handle case where 3Dmol is not loaded yet
        viewerRef.current.innerHTML = "<p class='text-muted-foreground'>Loading 3D viewer...</p>"
    }
  }, [structureData, format]);

  return (
    <div 
      ref={viewerRef} 
      className="w-full h-full bg-muted rounded-lg relative"
      style={{ minHeight: '400px' }}
    />
  );
};

export default MoleculeViewer3D;
