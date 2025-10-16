
import argparse
from src.orchestration.swarm_manager import SwarmManager

if __name__ == "__main__":
    """
    Main entry point for the Guided Swarm Drug Discovery application.
    
    Initializes and runs the SwarmManager, which orchestrates the multi-agent workflow.
    Example:
        python src/orchestration/main.py --disease "Lung Cancer"
    """
    parser = argparse.ArgumentParser(description="Run the Guided Swarm Drug Discovery Pipeline.")
    parser.add_argument(
        "--disease", 
        type=str, 
        default="Breast Cancer", 
        help="The name of the disease to analyze (must match an entry in config/diseases.yaml)."
    )
    args = parser.parse_args()
    
    # Initialize and run the Swarm Manager
    manager = SwarmManager(disease_name=args.disease)
    manager.run_swarm()
