"""Script to download necessary data for the project."""

import os
import requests
from pathlib import Path

# Define data URLs and corresponding file paths
# TODO: Add actual URLs to data sources
DATA_SOURCES = {
    "gwas_catalog.tsv": "http://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST000528/GCST000528_build37.tsv",
    # Add other data sources here
}

def download_data():
    """Downloads and saves the data files."""
    raw_data_dir = Path(__file__).parent.parent / "data" / "raw" / "gwas"
    raw_data_dir.mkdir(parents=True, exist_ok=True)

    for filename, url in DATA_SOURCES.items():
        filepath = raw_data_dir / filename
        if not filepath.exists():
            print(f"Downloading {filename} from {url}...")
            try:
                response = requests.get(url, stream=True)
                response.raise_for_status() # Raise an exception for bad status codes
                with open(filepath, 'wb') as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        f.write(chunk)
                print(f"Successfully downloaded {filename}")
            except requests.exceptions.RequestException as e:
                print(f"Error downloading {filename}: {e}")
        else:
            print(f"{filename} already exists. Skipping download.")

if __name__ == "__main__":
    download_data()
