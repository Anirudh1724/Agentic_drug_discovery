
#!/bin/bash

# This script automates the downloading of all required datasets.
# It reads the disease configurations and triggers the downloaders.

# Ensure the virtual environment is activated
if [ -d "venv" ]; then
    echo "Activating Python virtual environment..."
    source venv/bin/activate
else
    echo "Warning: Virtual environment 'venv' not found. Running with system Python."
fi

# Set the Python path
export PYTHONPATH=$(pwd)

# A simple Python script to trigger the downloaders based on the config files
# This is more robust than parsing YAML in bash.

cat << EOF > .tmp_setup_data.py
import yaml
from src.data_acquisition.expression_loader import ExpressionLoader
from src.data_acquisition.gwas_loader import GWASLoader
from src.data_acquisition.network_loader import NetworkLoader
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def setup_all_data():
    with open('config/diseases.yaml', 'r') as f:
        disease_configs = yaml.safe_load(f)
    
    for disease in disease_configs['diseases']:
        logging.info(f"--- Downloading data for {disease['name']} ---")
        
        # Download expression data
        exp_loader = ExpressionLoader(tcga_id=disease['tcga_id'])
        exp_loader.download_data()
        
        # Download GWAS data
        gwas_loader = GWASLoader(gwas_url=disease['gwas_url'])
        gwas_loader.download_data()
        
        # Download network data
        net_loader = NetworkLoader(string_url=disease['string_network_url'])
        net_loader.download_data()

if __name__ == "__main__":
    setup_all_data()

EOF

# Run the temporary Python script
echo "Starting data download process..."
python .tmp_setup_data.py

# Clean up the temporary script
rm .tmp_setup_data.py

echo "Data setup complete. Raw data is in the data/raw/ directory."
