import { useState, useEffect, useContext } from 'react';
import { Button } from '@/components/ui/button';
import { useToast } from "@/components/ui/use-toast";
import { AppContext } from '../context/AppContext';

const PipelineControl = ({ setResults }) => {
  const { pipelineStatus, setPipelineStatus } = useContext(AppContext);
  const [disease, setDisease] = useState('Breast Cancer');
  const { toast } = useToast();

  const startPipeline = async () => {
    setPipelineStatus('running');
    toast({ title: "Pipeline Started", description: `The drug discovery pipeline is now running for ${disease}.` });
    try {
      const response = await fetch('http://127.0.0.1:5001/run_pipeline', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ disease: disease }),
      });
      if (response.status === 202) {
        // Poll for results
        pollForResults();
      } else {
        toast({ title: "Error", description: "Failed to start the pipeline." });
        setPipelineStatus('failed');
      }
    } catch (error) {
      toast({ title: "Error", description: "Failed to connect to the backend." });
      setPipelineStatus('failed');
    }
  };

  const pollForResults = () => {
    const interval = setInterval(async () => {
      try {
        const response = await fetch('http://127.0.0.1:5001/get_results');
        const data = await response.json();
        if (data.status === 'completed') {
          setPipelineStatus('completed');
          setResults(data.results);
          clearInterval(interval);
          toast({ title: "Pipeline Completed", description: "The pipeline has finished successfully." });
        } else if (data.status === 'failed') {
          setPipelineStatus('failed');
          clearInterval(interval);
          toast({ title: "Pipeline Failed", description: data.error });
        }
      } catch (error) {
        setPipelineStatus('failed');
        clearInterval(interval);
        toast({ title: "Error", description: "Failed to get results from the backend." });
      }
    }, 5000); // Poll every 5 seconds
  };

  return (
    <div className="flex items-center space-x-4 p-4 bg-card rounded-lg shadow-md">
      <select 
        value={disease} 
        onChange={(e) => setDisease(e.target.value)}
        className="w-[180px] h-10 rounded-md border border-input bg-background px-3 py-2 text-sm ring-offset-background focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2"
        disabled={pipelineStatus === 'running'}
      >
        <option value="Breast Cancer">Breast Cancer</option>
        <option value="Lung Cancer">Lung Cancer</option>
      </select>
      <Button onClick={startPipeline} disabled={pipelineStatus === 'running'}>
        {pipelineStatus === 'running' ? 'Pipeline Running...' : 'Start Pipeline'}
      </Button>
      <div>
        <p className="text-sm font-medium">Pipeline Status: <span className={`font-bold ${pipelineStatus === 'completed' ? 'text-green-500' : pipelineStatus === 'failed' ? 'text-red-500' : 'text-yellow-500'}`}>{pipelineStatus}</span></p>
      </div>
    </div>
  );
};

export default PipelineControl;
