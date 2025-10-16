
import yaml
import logging
import pandas as pd

# Data and Preprocessing
from src.data_acquisition.expression_loader import ExpressionLoader
from src.data_acquisition.gwas_loader import GWASLoader
from src.data_acquisition.network_loader import NetworkLoader
from src.preprocessing.data_integrator import DataIntegrator

# Agents
from src.agents.target_hunter import TargetHunterAgent
from src.agents.validator import ValidatorAgent
from src.agents.explainer import ExplainerAgent

# Collaboration
from src.collaboration.decision_theater import DecisionTheater

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class SwarmManager:
    """Orchestrates the collaborative workflow of the multi-agent swarm."""

    def __init__(self, disease_name):
        self.disease_name = disease_name
        self.agent_configs, self.disease_configs, self.prompt_configs = self.load_configs()
        self.disease_info = next((d for d in self.disease_configs['diseases'] if d['name'] == disease_name), None)
        
        self.theater = DecisionTheater()
        self.agents = self._initialize_agents()
        self.final_results = {}

    def load_configs(self):
        """Loads all YAML configurations."""
        with open('config/agent_configs.yaml', 'r') as f:
            agent_configs = yaml.safe_load(f)
        with open('config/diseases.yaml', 'r') as f:
            disease_configs = yaml.safe_load(f)
        with open('config/agent_prompts.yaml', 'r') as f:
            prompt_configs = yaml.safe_load(f)
        return agent_configs, disease_configs, prompt_configs

    def _initialize_agents(self):
        """Creates agent instances from configs and registers them with the theater."""
        agents = {}
        agent_map = {
            "TargetHunter": TargetHunterAgent,
            "Validator": ValidatorAgent,
            "Explainer": ExplainerAgent
        }
        for config in self.agent_configs['agents']:
            agent_class = agent_map.get(config['type'])
            if agent_class:
                prompts = self.prompt_configs['prompts'][config['name']]
                agent = agent_class(
                    name=config['name'],
                    goals=prompts['goals']
                )
                agents[config['name']] = agent
                self.theater.register_agent(agent)
        logging.info(f"Initialized {len(agents)} agents.")
        return agents

    def _load_and_integrate_data(self):
        """Handles all data loading and integration."""
        if not self.disease_info:
            raise ValueError(f"Disease '{self.disease_name}' not found in config.")

        logging.info(f"--- Step 1: Data Loading & Integration for {self.disease_name} ---")
        exp_loader = ExpressionLoader(tcga_id=self.disease_info['tcga_id'])
        exp_df = exp_loader.get_dataframe()

        gwas_loader = GWASLoader(gwas_url=self.disease_info['gwas_url'])
        gwas_df = gwas_loader.get_dataframe()

        net_loader = NetworkLoader(string_url=self.disease_info['string_network_url'])
        net_graph = net_loader.get_graph()

        integrator = DataIntegrator(exp_df, gwas_df, net_graph)
        integrated_df = integrator.integrate_data()
        return integrated_df, net_graph

    def run_swarm(self):
        """Executes the full collaborative agent workflow."""
        integrated_data, network_graph = self._load_and_integrate_data()

        # === Step 2: Target Identification ===
        logging.info("--- Step 2: Target Identification ---")
        hunter = self.agents['TargetHunterAgent']
        potential_targets = hunter.analyze(integrated_data.copy(), network_graph)
        self.theater.post_message(hunter.name, "potential_targets", hunter.report())

        # === Step 3: Validation & Collaboration ===
        logging.info("--- Step 3: Validation & Collaboration ---")
        validator = self.agents['ValidatorAgent']
        # Validator retrieves the message from the theater
        hunter_messages = self.theater.get_messages("potential_targets")
        if not hunter_messages:
            logging.error("Validator found no targets to validate. Aborting.")
            return

        targets_to_validate = hunter_messages[0]['content']['results']
        validation_results = validator.analyze(targets_to_validate)
        self.theater.post_message(validator.name, "validation_feedback", validator.report())

        # === Step 4: Consensus & Finalization ===
        logging.info("--- Step 4: Consensus & Finalization ---")
        validated_targets = validation_results[validation_results['validation_status'] == 'Validated']
        final_targets = validated_targets.sort_values(by='TargetScore', ascending=False)
        self.final_results['final_targets'] = final_targets
        logging.info(f"Consensus reached. {len(final_targets)} targets finalized.")

        # Save the final results for the dashboard
        output_path = "data/results/final_targets.csv"
        final_targets.to_csv(output_path)
        logging.info(f"Final results saved to {output_path}")

        # === Step 5: Explanation ===
        logging.info("--- Step 5: Explanation ---")
        explainer = self.agents['ExplainerAgent']
        explanations = explainer.analyze(final_targets)
        self.final_results['explanations'] = explanations
        
        # --- Workflow Complete ---
        logging.info("--- Swarm Workflow Finished Successfully ---")
        print("\n--- Top 5 Final Targets ---")
        print(self.final_results['final_targets'].head())
        print("\n--- Explanations for Top Targets ---")
        for gene, explanation in self.final_results['explanations'].items():
            print(f"\n* Explanation for {gene}:\n{explanation}")
