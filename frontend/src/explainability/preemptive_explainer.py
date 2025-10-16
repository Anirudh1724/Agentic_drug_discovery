import shap
import pandas as pd
import logging
from sklearn.ensemble import RandomForestRegressor
import numpy as np

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class PreemptiveExplainer:
    """
    Generates explanations for why certain targets were prioritized.
    Uses SHAP (SHapley Additive exPlanations) for feature attribution.
    """
    def __init__(self, model, data, feature_names):
        """
        Initializes the explainer.

        Args:
            model: A trained model used for prediction (e.g., a regressor for TargetScore).
            data (pd.DataFrame): The data used for explanations (features).
            feature_names (list): List of feature names.
        """
        self.model = model
        self.data = data
        self.feature_names = feature_names
        self.explainer = shap.TreeExplainer(self.model)
        self.shap_values = self.explainer.shap_values(self.data)

    def generate_feature_attributions(self, target_index):
        """
        Generates SHAP values for a specific target to explain its score.

        Args:
            target_index (int): The index of the target in the data.

        Returns:
            A dictionary of feature attributions.
        """
        if target_index >= len(self.data):
            logging.error("Target index out of bounds.")
            return None
        
        shap_values_for_instance = self.shap_values[target_index]
        feature_attributions = dict(zip(self.feature_names, shap_values_for_instance))
        
        logging.info(f"Generated feature attributions for target at index {target_index}.")
        return feature_attributions

    def generate_textual_rationale(self, target_id, feature_attributions):
        """
        Creates a human-readable rationale for a target's score.

        Args:
            target_id (str): The ID of the target (e.g., gene name).
            feature_attributions (dict): The feature attributions from SHAP.

        Returns:
            A string containing the explanation.
        """
        sorted_features = sorted(feature_attributions.items(), key=lambda item: abs(item[1]), reverse=True)
        
        rationale = f"Explanation for target {target_id}:\n"
        rationale += "The prioritization score was driven by the following factors:\n"
        
        for feature, value in sorted_features[:3]: # Top 3 features
            if value > 0:
                impact = "positively"
            else:
                impact = "negatively"
            rationale += f"- The feature '{feature}' had a strong {impact} impact on the score (SHAP value: {value:.4f}).\n"
            
        return rationale

if __name__ == '__main__':
    # Example Usage
    # 1. Create dummy data and a model
    # This simulates the data that would be used to train a model to predict TargetScore
    X = pd.DataFrame({
        'ExpressionScore': np.random.rand(10),
        'GWASScore': np.random.rand(10),
        'NetworkScore': np.random.rand(10)
    })
    y = X['ExpressionScore'] * 0.5 + X['GWASScore'] * 0.3 + X['NetworkScore'] * 0.2
    
    # Train a simple model
    model = RandomForestRegressor(n_estimators=10, random_state=42)
    model.fit(X, y)
    
    target_genes = [f'GENE_{i}' for i in range(10)]
    X.index = target_genes

    # 2. Initialize the explainer
    explainer = PreemptiveExplainer(model, X, feature_names=X.columns)
    
    # 3. Explain a specific target (e.g., the first one)
    target_to_explain_id = target_genes[0]
    target_to_explain_idx = 0
    
    print(f"--- Generating explanation for {target_to_explain_id} ---")
    attributions = explainer.generate_feature_attributions(target_to_explain_idx)
    
    if attributions:
        print("\nFeature Attributions (SHAP values):")
        print(attributions)
        
        # 4. Generate a textual rationale
        rationale = explainer.generate_textual_rationale(target_to_explain_id, attributions)
        print("\nTextual Rationale:")
        print(rationale)