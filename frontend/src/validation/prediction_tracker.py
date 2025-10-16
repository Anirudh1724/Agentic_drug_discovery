"""Module for the Prediction Tracker."""

from typing import Any, Dict

class PredictionTracker:
    """Logs and validates predictions made by agents."""

    def __init__(self):
        """Initializes the PredictionTracker."""
        self.predictions = []

    def log_prediction(self, agent_name: str, prediction: Any, confidence: float):
        """Logs a prediction made by an agent.

        Args:
            agent_name: The name of the agent making the prediction.
            prediction: The prediction itself.
            confidence: The agent's confidence in the prediction.
        """
        log_entry = {
            "agent_name": agent_name,
            "prediction": prediction,
            "confidence": confidence,
            "validated": False,
            "outcome": None
        }
        self.predictions.append(log_entry)
        print(f"Prediction logged from {agent_name}.")

    def validate_prediction(self, prediction_index: int, outcome: bool):
        """Validates a prediction with a ground truth outcome.

        Args:
            prediction_index: The index of the prediction to validate.
            outcome: The actual outcome (True for success, False for failure).
        """
        if 0 <= prediction_index < len(self.predictions):
            self.predictions[prediction_index]["validated"] = True
            self.predictions[prediction_index]["outcome"] = outcome
            print(f"Prediction {prediction_index} validated.")
