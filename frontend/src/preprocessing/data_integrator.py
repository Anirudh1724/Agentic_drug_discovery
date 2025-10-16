import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import logging
import os

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class DataIntegrator:
    """
    Integrates multi-omics data (expression, GWAS) and performs preprocessing.
    """
    def __init__(self, expression_df, gwas_df, network_graph):
        """
        Initializes the integrator with dataframes and a network graph.

        Args:
            expression_df (pd.DataFrame): DataFrame of gene expression data.
            gwas_df (pd.DataFrame): DataFrame of GWAS summary statistics.
            network_graph (nx.Graph): networkx graph of PPIs.
        """
        self.expression_df = expression_df
        self.gwas_df = gwas_df
        self.network_graph = network_graph
        self.integrated_data = None

    def integrate_data(self):
        """
        Merges expression and GWAS data based on common genes.
        """
        logging.info("Integrating expression and GWAS data...")
        if self.expression_df is None or self.gwas_df is None:
            logging.error("Expression or GWAS data is missing.")
            return None

        # Aggregate GWAS p-values by gene, taking the minimum p-value for each
        gwas_agg = self.gwas_df.groupby('gene')['p_value'].min().reset_index()
        gwas_agg.rename(columns={'p_value': 'gwas_p_value'}, inplace=True)
        
        # Ensure gene identifiers are compatible
        self.expression_df.index.name = 'gene'
        
        # Merge dataframes
        self.integrated_data = pd.merge(self.expression_df.reset_index(), gwas_agg, on='gene', how='inner')
        self.integrated_data.set_index('gene', inplace=True)
        
        # Add network features (e.g., degree centrality)
        if self.network_graph is not None:
            degrees = dict(self.network_graph.degree())
            self.integrated_data['network_degree'] = self.integrated_data.index.map(degrees).fillna(0)

        logging.info(f"Integrated data has {self.integrated_data.shape[0]} genes.")
        return self.integrated_data

    def preprocess_and_reduce(self, n_components=10, output_path="data/processed/integrated_data.csv"):
        """
        Normalizes the data and applies PCA for dimensionality reduction.

        Args:
            n_components (int): Number of principal components to keep.
            output_path (str): Path to save the processed data.
        """
        if self.integrated_data is None:
            logging.error("No integrated data to preprocess. Run integrate_data() first.")
            return None

        logging.info("Normalizing data and applying PCA...")
        # Separate features for scaling
        features = self.integrated_data.drop(columns=['gwas_p_value', 'network_degree']).columns
        
        # Scale expression data
        scaler = StandardScaler()
        scaled_features = scaler.fit_transform(self.integrated_data[features])
        
        # Apply PCA
        pca = PCA(n_components=n_components)
        principal_components = pca.fit_transform(scaled_features)
        
        # Create a new DataFrame with reduced dimensions
        pca_df = pd.DataFrame(principal_components, 
                              columns=[f'PC_{i+1}' for i in range(n_components)],
                              index=self.integrated_data.index)
        
        # Combine PCA results with other scores
        final_df = pd.concat([pca_df, self.integrated_data[['gwas_p_value', 'network_degree']]], axis=1)
        
        # Save the processed data
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        final_df.to_csv(output_path)
        logging.info(f"Processed data saved to {output_path}")
        
        self.integrated_data = final_df
        return self.integrated_data

if __name__ == '__main__':
    # Example Usage (with dummy data)
    from src.data_acquisition.expression_loader import ExpressionLoader
    from src.data_acquisition.gwas_loader import GWASLoader
    from src.data_acquisition.network_loader import NetworkLoader

    # 1. Load data
    exp_loader = ExpressionLoader("BRCA")
    exp_loader.download_data()
    exp_df = exp_loader.get_dataframe()

    gwas_loader = GWASLoader("GCST004988")
    gwas_loader.download_data()
    gwas_df = gwas_loader.get_dataframe()

    net_loader = NetworkLoader("https://string-db.org/api/tsv/network?species=9606&identifiers=BRCA1,TP53")
    net_loader.download_data()
    net_graph = net_loader.get_graph()

    # 2. Integrate data
    integrator = DataIntegrator(exp_df, gwas_df, net_graph)
    integrator.integrate_data()
    processed_data = integrator.preprocess_and_reduce()

    if processed_data is not None:
        print("Data integration and preprocessing complete:")
        print(processed_data.head())