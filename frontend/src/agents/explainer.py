
import pandas as pd
import logging
from src.agents.base_agent import BaseAgent

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class ExplainerAgent(BaseAgent):
    """
    An agent that generates human-readable explanations for the final, validated targets.
    """
    def __init__(self, name, model_type="gpt-4o-mini", goals=None, trust_threshold=0.8):
        super().__init__(name, model_type, goals, trust_threshold)
        self.explanations = None

    def analyze(self, final_targets):
        """
        Generates textual explanations for the top targets using an LLM.

        Args:
            final_targets (pd.DataFrame): The final, validated list of targets.

        Returns:
            dict: A dictionary mapping target IDs to their explanations.
        """
        logging.info(f"{self.name} is generating explanations for top targets...")
        if final_targets is None or final_targets.empty:
            logging.warning("No final targets provided for explanation.")
            return None

        top_targets = final_targets.head(3)
        explanations = {}

        for gene, data in top_targets.iterrows():
            prompt = f"""The gene '{gene}' was identified as a high-priority drug target.
            Its scores are: TargetScore={data['TargetScore']:.2f}, GWASScore={data['GWASScore']:.2f}, ExpressionScore={data['ExpressionScore']:.2f}.
            Based on this, please generate a brief, compelling, one-paragraph rationale for why this gene is a promising drug target for a presentation to non-expert stakeholders."""
            
            explanation = self.query_llm(prompt)
            if explanation:
                explanations[gene] = explanation
                logging.info(f"Generated explanation for {gene}.")
        
        self.explanations = explanations
        return self.explanations

    def communicate(self, message, recipient):
        pass # Will be handled by the SwarmManager

    def report(self):
        """
        Generates a final report containing the explanations.
        """
        if self.explanations is None:
            return None
        
        return {
            "agent_name": self.name,
            "results": self.explanations,
            "summary": f"Generated explanations for {len(self.explanations)} targets."
        }
