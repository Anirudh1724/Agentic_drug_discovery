import pandas as pd
import logging
from src.agents.base_agent import BaseAgent
from src.analysis.target_scorer import TargetScorer

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class TargetHunterAgent(BaseAgent):
    """
    An agent that identifies and ranks potential drug targets from integrated multi-omics data.
    """
    def __init__(self, name, model_type="gpt-4o-mini", goals=None, trust_threshold=0.85):
        super().__init__(name, model_type, goals, trust_threshold)
        self.results = None

    def analyze(self, integrated_data, network_graph):
        """
        Analyzes the integrated data to identify and score potential targets.

        Args:
            integrated_data (pd.DataFrame): The integrated and preprocessed data.
            network_graph (nx.Graph): The protein-protein interaction network.

        Returns:
            pd.DataFrame: A DataFrame of ranked targets.
        """
        logging.info(f"{self.name} is starting target analysis...")
        if integrated_data is None:
            logging.error("Input data is missing.")
            return None

        # Initialize the target scorer
        scorer = TargetScorer(integrated_data, network_graph)
        
        # Calculate scores
        scored_targets = scorer.calculate_all_scores()
        
        # Rank targets based on the unified TargetScore
        ranked_targets = scored_targets.sort_values(by='TargetScore', ascending=False)
        
        self.results = ranked_targets
        logging.info(f"Identified and ranked {len(ranked_targets)} potential targets.")
        
        # Save results to a CSV file
        output_path = "data/results/target_scores.csv"
        ranked_targets.to_csv(output_path)
        logging.info(f"Ranked targets saved to {output_path}")
        
        return self.results

    def communicate(self, message, recipient):
        """
        For now, this is a placeholder for future inter-agent communication.
        """
        logging.info(f"{self.name} sending message to {recipient.name}: {message}")
        # In a real system, this would use a message queue or event bus
        pass

    def report(self):
        """
        Generates a report of the top-ranked targets.
        """
        if self.results is None or self.results.empty:
            logging.warning("No analysis has been run or no targets were found.")
            return {
                "agent_name": self.name,
                "top_targets": {},
                "summary": "No potential targets were identified in the analysis."
            }
        
        report_data = {
            "agent_name": self.name,
            "results": self.results, # Standardize the key to 'results'
            "summary": f"Found {len(self.results)} targets, with the top candidate being {self.results.index[0]}."
        }
        
        # Use LLM to generate a brief summary
        top_5_genes = ", ".join(self.results.head(5).index)
        prompt = f"Briefly summarize the significance of identifying these top 5 genes as potential drug targets: {top_5_genes}."
        llm_summary = self.query_llm(prompt)
        if llm_summary:
            report_data["llm_summary"] = llm_summary

        return report_data

if __name__ == '__main__':
    # Example usage with dummy data
    from src.preprocessing.data_integrator import DataIntegrator
    from src.data_acquisition.expression_loader import ExpressionLoader
    from src.data_acquisition.gwas_loader import GWASLoader
    from src.data_acquisition.network_loader import NetworkLoader

    # 1. Load and integrate data
    exp_loader = ExpressionLoader("BRCA")
    exp_loader.download_data()
    exp_df = exp_loader.get_dataframe()

    gwas_loader = GWASLoader("GCST004988")
    gwas_loader.download_data()
    gwas_df = gwas_loader.get_dataframe()

    net_loader = NetworkLoader("https://string-db.org/api/tsv/network?species=9606&identifiers=BRCA1,TP53")
    net_loader.download_data()
    net_graph = net_loader.get_graph()

    integrator = DataIntegrator(exp_df, gwas_df, net_graph)
    integrated_df = integrator.integrate_data()

    # 2. Run the TargetHunterAgent
    hunter = TargetHunterAgent(name="TestHunter")
    ranked_targets = hunter.analyze(integrated_df, net_graph)

    if ranked_targets is not None:
        print("Target Hunter Agent finished analysis:")
        print(ranked_targets.head())
        
        # 3. Generate a report
        final_report = hunter.report()
        print("\nFinal Report:")
        import json
        print(json.dumps(final_report, indent=2))