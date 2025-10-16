import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Sidebar from './components/Sidebar';
import Navbar from './components/Navbar';
import Dashboard from './pages/Dashboard';
import Targets from './pages/Targets';
import Molecules from './pages/Molecules';
import Docking from './pages/Docking';
import Admet from './pages/Admet';
import Reports from './pages/Reports';
import Settings from './pages/Settings';
import { Toaster } from "@/components/ui/toaster";
import { useContext } from 'react';
import { AppContext } from './context/AppContext';
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
} from "@/components/ui/dialog";
import MoleculeViewer3D from './components/MoleculeViewer3D';

function App() {
  const { isViewerOpen, closeViewer, selectedItem } = useContext(AppContext);

  return (
    <Router>
      <div className="flex h-screen bg-background text-foreground">
        <Sidebar />
        <div className="flex-1 flex flex-col overflow-hidden">
          <Navbar />
          <main className="flex-1 overflow-x-hidden overflow-y-auto bg-background p-8">
            <Routes>
              <Route path="/" element={<Dashboard />} />
              <Route path="/targets" element={<Targets />} />
              <Route path="/molecules" element={<Molecules />} />
              <Route path="/docking" element={<Docking />} />
              <Route path="/admet" element={<Admet />} />
              <Route path="/reports" element={<Reports />} />
              <Route path="/settings" element={<Settings />} />
            </Routes>
          </main>
        </div>
      </div>

      <Dialog open={isViewerOpen} onOpenChange={closeViewer}>
        <DialogContent className="max-w-3xl h-3/4 flex flex-col">
          <DialogHeader>
            <DialogTitle>3D Structure Viewer: {selectedItem?.gene || selectedItem?.smiles}</DialogTitle>
          </DialogHeader>
          <div className="flex-1">
            {selectedItem && (
                <MoleculeViewer3D 
                    structureData={selectedItem.smiles || selectedItem.gene} 
                    format={selectedItem.smiles ? 'smi' : 'pdb'} 
                />
            )}
          </div>
        </DialogContent>
      </Dialog>
      <Toaster />
    </Router>
  );
}

export default App;
