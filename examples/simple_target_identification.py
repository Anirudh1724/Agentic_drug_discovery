"""A simple example of running the target identification pipeline."""

import yaml
from pathlib import Path
from src.orchestration.pipeline import GuidedSwarmPipeline

def main():
    """Main function to run the simple example."""
    # Load disease configuration
    config_path = Path(__file__).parent.parent / "config" / "diseases.yaml"
    with open(config_path, 'r') as f:
        diseases = yaml.safe_load(f)
    
    diabetes_config = diseases['type_2_diabetes']

    # Initialize and run the pipeline
    pipeline = GuidedSwarmPipeline(disease_config=diabetes_config)
    pipeline.run()

if __name__ == "__main__":
    main()
