"""A more comprehensive demo of the full drug discovery pipeline."""

import yaml
from pathlib import Path
from src.orchestration.pipeline import GuidedSwarmPipeline

# TODO: Import other necessary modules as the pipeline grows

def main():
    """Main function to run the full pipeline demo."""
    print("--- Full Pipeline Demo --- ")
    print("This demo will showcase more features as they are implemented.")

    # Load disease configuration
    config_path = Path(__file__).parent.parent / "config" / "diseases.yaml"
    with open(config_path, 'r') as f:
        diseases = yaml.safe_load(f)
    
    alzheimers_config = diseases['alzheimers']

    # TODO: Implement a more complete pipeline run
    # pipeline = GuidedSwarmPipeline(disease_config=alzheimers_config)
    # pipeline.run()

    print("Full pipeline demo is a work in progress.")

if __name__ == "__main__":
    main()
