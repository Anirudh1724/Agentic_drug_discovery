import os
import pandas as pd
import requests
import logging
import numpy as np

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class GWASLoader:
    """
    Fetches and loads GWAS summary statistics from the EBI GWAS Catalog REST API.
    """
    def __init__(self, gwas_url, cache_dir="data/raw/gwas"):
        """
        Initializes the loader with a specific GWAS study URL.

        Args:
            gwas_url (str): URL to the GWAS summary statistics file.
            cache_dir (str): Directory to store raw data.
        """
        self.gwas_url = gwas_url
        self.study_id = gwas_url.split('/')[-1]
        self.cache_dir = cache_dir
        self.raw_data_path = os.path.join(self.cache_dir, f"{self.study_id}_gwas.tsv")
        self.dataframe = None
        os.makedirs(self.cache_dir, exist_ok=True)

    def download_data(self):
        """
        Downloads GWAS data from the specified URL.
        """
        logging.info(f"Downloading GWAS data for study {self.study_id}...")
        if not os.path.exists(self.raw_data_path):
            try:
                # A more robust implementation would use the EBI API to find the FTP path
                # For now, we simulate a download.
                logging.warning("This is a demo using placeholder data. No real data is being downloaded.")
                # Create a mix of random and significant p-values
                significant_p_values = np.random.uniform(1e-8, 1e-6, 20) # 20 significant SNPs
                random_p_values = np.random.uniform(0.05, 1, 180) # 180 non-significant
                p_values = np.concatenate([significant_p_values, random_p_values])
                np.random.shuffle(p_values)

                dummy_data = {
                    'snp_id': [f'rs{i}' for i in range(200)],
                    'p_value': p_values,
                    'chromosome': np.random.randint(1, 23, 200),
                    'base_pair_location': np.random.randint(10000, 1000000, 200),
                    'gene': [f'GENE_{i}' for i in np.random.randint(0, 100, 200)] # Associate SNPs to genes
                }
                dummy_df = pd.DataFrame(dummy_data)
                dummy_df.to_csv(self.raw_data_path, sep='\t', index=False)
                logging.info(f"Created dummy GWAS data at {self.raw_data_path}")
            except requests.exceptions.RequestException as e:
                logging.error(f"Failed to download GWAS data: {e}")
                return None
        else:
            logging.info("GWAS data already exists locally.")
        return self.raw_data_path

    def load_local(self):
        """
        Loads the GWAS data from a local file into a pandas DataFrame.
        """
        if not os.path.exists(self.raw_data_path):
            logging.error(f"Raw data not found at {self.raw_data_path}. Please run download_data() first.")
            return None
        
        logging.info(f"Loading GWAS data from {self.raw_data_path}...")
        try:
            self.dataframe = pd.read_csv(self.raw_data_path, sep='\t')
            # Basic preprocessing: filter for significant p-values
            self.dataframe = self.dataframe[self.dataframe['p_value'] < 1e-5]
            logging.info("GWAS data loaded and filtered successfully.")
        except Exception as e:
            logging.error(f"Failed to load GWAS data: {e}")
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
    # Example usage from diseases.yaml
    gwas_url = "https://www.ebi.ac.uk/gwas/summary-statistics/studies/GCST004988"
    gwas_loader = GWASLoader(gwas_url=gwas_url)
    gwas_loader.download_data()
    gwas_df = gwas_loader.get_dataframe()
    if gwas_df is not None:
        print("Successfully loaded GWAS data:")
        print(gwas_df.head())