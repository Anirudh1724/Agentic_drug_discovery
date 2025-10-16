import pandas as pd
import networkx as nx
import numpy as np
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def safe_normalize(series):
    """Min-max normalizes a pandas Series, handling cases where max equals min."""
    min_val = series.min()
    max_val = series.max()
    if max_val - min_val == 0:
        return pd.Series(0.0, index=series.index)
    return (series - min_val) / (max_val - min_val)

class TargetScorer:
    """
    Calculates various scores for potential drug targets based on integrated data.
    """
    def __init__(self, integrated_data, network_graph):
        """
        Initializes the scorer.

        Args:
            integrated_data (pd.DataFrame): DataFrame with integrated multi-omics data.
            network_graph (nx.Graph): PPI network.
        """
        self.data = integrated_data
        self.graph = network_graph

    def calculate_differential_expression_score(self, method='abs_mean_diff'):
        """
        Calculates a score based on differential gene expression.
        For this demo, we'll use the mean expression as a proxy.
        A real implementation would compare tumor vs. normal samples.
        """
        logging.info("Calculating differential expression scores...")
        if method == 'abs_mean_diff':
            # Placeholder: Calculate mean expression across samples
            exp_cols = [col for col in self.data.columns if col.startswith('sample_')]
            self.data['ExpressionScore'] = self.data[exp_cols].mean(axis=1)
            # Normalize the score
            self.data['ExpressionScore'] = safe_normalize(self.data['ExpressionScore'])
        return self.data

    def calculate_gwas_score(self):
        """
        Converts GWAS p-values into a score.
        Lower p-value = higher score.
        """
        logging.info("Calculating GWAS scores...")
        # Use -log10 of p-value; handle p-values of 0
        self.data['GWASScore'] = -np.log10(self.data['gwas_p_value'].replace(0, 1e-300))
        # Normalize
        self.data['GWASScore'] = safe_normalize(self.data['GWASScore'])
        return self.data

    def calculate_network_centrality_score(self):
        """
        Calculates centrality metrics (degree, betweenness) for genes in the network.
        """
        if self.graph is None:
            logging.warning("Network graph not provided. Skipping centrality calculation.")
            self.data['NetworkScore'] = 0
            return self.data

        logging.info("Calculating network centrality scores...")
        degree = nx.degree_centrality(self.graph)
        betweenness = nx.betweenness_centrality(self.graph)

        # Map scores to the data
        self.data['degree_centrality'] = self.data.index.map(degree).fillna(0)
        self.data['betweenness_centrality'] = self.data.index.map(betweenness).fillna(0)

        # Combine into a single network score (simple average for now)
        self.data['NetworkScore'] = (self.data['degree_centrality'] + self.data['betweenness_centrality']) / 2
        # Normalize
        self.data['NetworkScore'] = safe_normalize(self.data['NetworkScore'])
        return self.data

    def calculate_unified_target_score(self, weights=None):
        """
        Combines all scores into a single, unified TargetScore.

        Args:
            weights (dict): A dictionary of weights for each score component.
        """
        if weights is None:
            weights = {'ExpressionScore': 0.4, 'GWASScore': 0.3, 'NetworkScore': 0.3}

        logging.info(f"Calculating unified TargetScore with weights: {weights}")
        self.data['TargetScore'] = (
            self.data['ExpressionScore'] * weights['ExpressionScore'] +
            self.data['GWASScore'] * weights['GWASScore'] +
            self.data['NetworkScore'] * weights['NetworkScore']
        )
        return self.data

    def calculate_all_scores(self, weights=None):
        """
        Runs all scoring methods and returns the final DataFrame.
        """
        self.calculate_differential_expression_score()
        self.calculate_gwas_score()
        self.calculate_network_centrality_score()
        self.calculate_unified_target_score(weights)
        
        return self.data[['ExpressionScore', 'GWASScore', 'NetworkScore', 'TargetScore']]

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

    # 2. Score targets
    scorer = TargetScorer(integrated_df, net_graph)
    scored_data = scorer.calculate_all_scores()

    print("Target scoring complete:")
    print(scored_data.sort_values(by='TargetScore', ascending=False).head())