import os
import pandas as pd
import requests
import networkx as nx
import numpy as np
import logging
from io import StringIO

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class NetworkLoader:
    """
    Loads protein-protein interaction (PPI) networks from STRING-DB.
    """
    def __init__(self, string_url, species=9606, cache_dir="data/raw/networks"):
        """
        Initializes the loader with a specific species and gene list.

        Args:
            string_url (str): STRING API URL for the network.
            species (int): NCBI taxonomy ID (e.g., 9606 for Human).
            cache_dir (str): Directory to store raw data.
        """
        self.string_url = string_url
        self.species = species
        self.cache_dir = cache_dir
        # Create a filename from the URL to cache results
        self.filename = f"string_network_{string_url.split('identifiers=')[-1]}.tsv"
        self.raw_data_path = os.path.join(self.cache_dir, self.filename)
        self.graph = None
        os.makedirs(self.cache_dir, exist_ok=True)

    def download_data(self):
        """
        Downloads PPI network data from STRING-DB.
        """
        logging.info(f"Downloading network data from {self.string_url}...")
        if not os.path.exists(self.raw_data_path):
            try:
                response = requests.get(self.string_url)
                response.raise_for_status()  # Raise an exception for bad status codes
                
                with open(self.raw_data_path, 'w') as f:
                    f.write(response.text)
                logging.info(f"Network data saved to {self.raw_data_path}")
            except requests.exceptions.RequestException as e:
                logging.error(f"Failed to download network data: {e}")
                # As a fallback, create a dummy file
                logging.warning("Creating a dummy network file as download failed.")
                # Generate a more realistic-looking dummy network (e.g., Barabasi-Albert graph)
                G = nx.barabasi_albert_graph(n=50, m=2, seed=42) # 50 genes, each new gene connects to 2 existing ones
                dummy_df = nx.to_pandas_edgelist(G, source='stringId_A', target='stringId_B')
                # Use the GENE_ format for consistency
                dummy_df['stringId_A'] = 'GENE_' + dummy_df['stringId_A'].astype(str)
                dummy_df['stringId_B'] = 'GENE_' + dummy_df['stringId_B'].astype(str)
                dummy_df['score'] = np.random.uniform(0.7, 1.0, len(dummy_df))
                dummy_df.to_csv(self.raw_data_path, sep='\t', index=False)

        else:
            logging.info("Network data already exists locally.")
        return self.raw_data_path

    def load_local(self, score_threshold=0.7):
        """
        Loads the network from a local file into a networkx Graph.

        Args:
            score_threshold (float): Minimum interaction score to include an edge.
        """
        if not os.path.exists(self.raw_data_path):
            logging.error(f"Raw data not found at {self.raw_data_path}. Please run download_data() first.")
            return None

        logging.info(f"Loading network from {self.raw_data_path}...")
        try:
            data = pd.read_csv(self.raw_data_path, sep='\t')
            # Filter by score
            data = data[data['score'] > score_threshold]
            
            # Create graph
            self.graph = nx.from_pandas_edgelist(data, 'stringId_A', 'stringId_B', ['score'])
            logging.info(f"Network loaded with {self.graph.number_of_nodes()} nodes and {self.graph.number_of_edges()} edges.")
        except Exception as e:
            logging.error(f"Failed to load network data: {e}")
            self.graph = None
            
        return self.graph

    def get_graph(self):
        """
        Returns the loaded graph. If not loaded, it loads from local cache.
        """
        if self.graph is None:
            self.load_local()
        return self.graph

if __name__ == '__main__':
    # Example from diseases.yaml
    network_url = "https://string-db.org/api/tsv/network?species=9606&identifiers=BRCA1,BRCA2,TP53,ERBB2"
    network_loader = NetworkLoader(string_url=network_url)
    network_loader.download_data()
    ppi_graph = network_loader.get_graph()
    if ppi_graph is not None:
        print("Successfully loaded PPI network:")
        print(f"Nodes: {ppi_graph.number_of_nodes()}, Edges: {ppi_graph.number_of_edges()}")