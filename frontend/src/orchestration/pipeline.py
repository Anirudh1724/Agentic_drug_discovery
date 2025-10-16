import yaml
import logging
import os
import json

from src.data_acquisition.expression_loader import ExpressionLoader
from src.data_acquisition.gwas_loader import GWASLoader
from src.data_acquisition.network_loader import NetworkLoader
from src.preprocessing.data_integrator import DataIntegrator
from src.agents.target_hunter import TargetHunterAgent
from src.agents.validator import ValidatorAgent
from src.tools_integration.molecule_generator import MoleculeGenerator
from src.tools_integration.docking_simulator import DockingSimulator
from src.tools_integration.admet_predictor import AdmetPredictor
from src.autonomy.trust_engine import TrustEngine

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def load_configs():
    """Loads agent and disease configurations from YAML files."""
    with open('config/agent_configs.yaml', 'r') as f:
        agent_configs = yaml.safe_load(f)
    with open('config/diseases.yaml', 'r') as f:
        disease_configs = yaml.safe_load(f)
    return agent_configs, disease_configs

def run_pipeline(disease_name="Breast Cancer"):
    """
    Executes the full drug discovery pipeline.
    """
    logging.info(f"--- Starting Drug Discovery Pipeline for {disease_name} ---")
    
    # 1. Load Configurations
    agent_configs, disease_configs = load_configs()
    disease_info = next((d for d in disease_configs['diseases'] if d['name'] == disease_name), None)
    if not disease_info:
        logging.error(f"Disease '{disease_name}' not found in config/diseases.yaml")
        return

    # 2. Data Acquisition
    exp_loader = ExpressionLoader(tcga_id=disease_info['tcga_id'])
    exp_loader.download_data()
    exp_df = exp_loader.get_dataframe()

    gwas_loader = GWASLoader(gwas_url=disease_info['gwas_url'])
    gwas_loader.download_data()
    gwas_df = gwas_loader.get_dataframe()

    net_loader = NetworkLoader(string_url=disease_info['string_network_url'])
    net_loader.download_data()
    net_graph = net_loader.get_graph()

    # 3. Data Integration
    integrator = DataIntegrator(exp_df, gwas_df, net_graph)
    integrated_df = integrator.integrate_data()
    if integrated_df is None:
        logging.error("Data integration failed. Aborting pipeline.")
        return

    # 4. Agent-based Analysis
    hunter_agent = TargetHunterAgent(name="TargetHunter")
    ranked_targets = hunter_agent.analyze(integrated_df.copy(), net_graph)
    
    validator_agent = ValidatorAgent()
    validated_targets = validator_agent.analyze(ranked_targets)

    # 5. Trust Engine
    trust_engine = TrustEngine([{'agent_name': 'Validator', 'results': validated_targets}], {'Validator': 0.7})
    final_targets = trust_engine.generate_final_targets()

    if final_targets is None or final_targets.empty:
        logging.warning("No final targets were validated.")
        return

    # Merge validation status back into the final targets
    final_targets = final_targets.merge(validated_targets[['validation_status']], left_index=True, right_index=True, how='left')
        
    top_targets = final_targets[final_targets['validation_status'] == 'Validated'].head(3)

    # 6. Molecule Generation, Docking, and ADMET Prediction
    mol_generator = MoleculeGenerator()
    docking_sim = DockingSimulator()
    admet_pred = AdmetPredictor()

    pipeline_results = {'targets': final_targets.to_dict('records'), 'molecules': {}}

    for target in top_targets.index:
        molecules = mol_generator.generate_molecules(target)
        pipeline_results['molecules'][target] = []
        for mol in molecules:
            docking_score = docking_sim.simulate_docking(mol, target)
            admet_props = admet_pred.predict_admet(mol)
            pipeline_results['molecules'][target].append({
                'smiles': mol,
                'docking_score': docking_score,
                'admet': admet_props
            })

    # 7. Save Results
    results_path = 'data/results/pipeline_results.json'
    with open(results_path, 'w') as f:
        json.dump(pipeline_results, f, indent=2)

    logging.info(f"--- Pipeline Finished Successfully. Results saved to {results_path} ---")
    return pipeline_results

if __name__ == '__main__':
    run_pipeline(disease_name="Breast Cancer")