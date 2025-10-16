import os
import pandas as pd
import requests
import logging
import numpy as np

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class ExpressionLoader:
    """
    Handles the download and preprocessing of TCGA gene expression data.
    """
    def __init__(self, tcga_id, cache_dir="data/raw/expression"):
        """
        Initializes the loader with a specific TCGA project ID.

        Args:
            tcga_id (str): The TCGA project ID (e.g., "BRCA").
            cache_dir (str): Directory to store raw data.
        """
        self.tcga_id = tcga_id
        self.cache_dir = cache_dir
        self.raw_data_path = os.path.join(self.cache_dir, f"{self.tcga_id}_expression.tsv")
        self.dataframe = None
        os.makedirs(self.cache_dir, exist_ok=True)

    def download_data(self, api_url="https://www.cbioportal.org/api/"):
        """
        Downloads expression data from the cBioPortal API.
        
        Note: This is a simplified example. Real-world usage may require handling
        pagination and more complex queries.
        """
        logging.info(f"Downloading expression data for {self.tcga_id}...")
        # This is a placeholder for a real API call.
        # A real implementation would query for a specific gene set and cancer study.
        # For demonstration, we create a dummy file.
        if not os.path.exists(self.raw_data_path):
            logging.warning("This is a demo using placeholder data. No real data is being downloaded.")
            dummy_data = {
                'gene_id': [f'GENE_{i}' for i in range(100)],
                'sample_1': np.random.rand(100) * 10,
                'sample_2': np.random.rand(100) * 10,
                'sample_3': np.random.rand(100) * 10,
            }
            dummy_df = pd.DataFrame(dummy_data)
            dummy_df.to_csv(self.raw_data_path, sep='\t', index=False)
            logging.info(f"Created dummy expression data at {self.raw_data_path}")
        else:
            logging.info("Expression data already exists locally.")
        return self.raw_data_path

    def load_local(self):
        """
        Loads the expression data from a local file into a pandas DataFrame.
        """
        if not os.path.exists(self.raw_data_path):
            logging.error(f"Raw data not found at {self.raw_data_path}. Please run download_data() first.")
            return None
        
        logging.info(f"Loading expression data from {self.raw_data_path}...")
        try:
            self.dataframe = pd.read_csv(self.raw_data_path, sep='\t')
            # Basic preprocessing: Set gene ID as index
            if 'gene_id' in self.dataframe.columns:
                self.dataframe.set_index('gene_id', inplace=True)
            logging.info("Expression data loaded successfully.")
        except Exception as e:
            logging.error(f"Failed to load expression data: {e}")
            self.dataframe = None
        
        return self.dataframe

    def get_dataframe(self):
        """
        Returns the loaded DataFrame. If not loaded, it loads from local cache.
        """
        if self.dataframe is None:
            self.load_local()
        return self.dataframe

if __name__ == '__main__':
    # Example usage:
    brca_loader = ExpressionLoader(tcga_id="BRCA")
    brca_loader.download_data()
    brca_df = brca_loader.get_dataframe()
    if brca_df is not None:
        print("Successfully loaded BRCA expression data:")
        print(brca_df.head())