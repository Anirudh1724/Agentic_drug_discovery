
"""
A mock docking simulator.
"""

import random

class DockingSimulator:
    """
    A mock docking simulator that returns a random docking score.
    """
    def simulate_docking(self, molecule_smiles, target_gene):
        """
        Simulates docking and returns a score.
        Scores are typically negative, with lower values indicating better binding.
        """
        print(f"Simulating docking for {molecule_smiles} on {target_gene}")
        # Simulate a docking score between -5.0 and -12.0
        score = - (random.random() * 7 + 5.0)
        return round(score, 2)
