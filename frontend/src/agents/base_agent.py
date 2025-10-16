from abc import ABC, abstractmethod
import os
import openai
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class BaseAgent(ABC):
    """
    Abstract base class for all agents in the drug discovery swarm.
    """
    def __init__(self, name, model_type="gpt-4o-mini", goals=None, trust_threshold=0.8):
        """
        Initializes the agent.

        Args:
            name (str): The name of the agent.
            model_type (str): The OpenAI model to use for analysis.
            goals (list): A list of goals for the agent.
            trust_threshold (float): The confidence level required to accept a result.
        """
        self.name = name
        self.model_type = model_type
        self.goals = goals if goals is not None else []
        self.trust_threshold = trust_threshold
        self.api_key = os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            logging.warning("OPENAI_API_KEY environment variable not set. LLM-based analysis will fail.")
            self.llm_client = None
        else:
            self.llm_client = openai.OpenAI(api_key=self.api_key)

    @abstractmethod
    def analyze(self, data):
        """
        Perform the core analysis task of the agent.
        
        Args:
            data: The input data for the analysis.
        
        Returns:
            A report or result of the analysis.
        """
        pass

    @abstractmethod
    def communicate(self, message, recipient):
        """
        Send a message to another agent.

        Args:
            message (str): The message content.
            recipient (BaseAgent): The agent to receive the message.
        """
        pass

    @abstractmethod
    def report(self):
        """
        Generate a final report of the agent's findings.
        
        Returns:
            A dictionary or object containing the report.
        """
        pass

    def query_llm(self, prompt, max_tokens=500):
        """
        Queries the configured OpenAI model.

        Args:
            prompt (str): The prompt to send to the LLM.
            max_tokens (int): The maximum number of tokens to generate.

        Returns:
            The response from the LLM, or None if an error occurs.
        """
        if not self.llm_client:
            logging.error("LLM client not initialized. Cannot query model.")
            return None
        try:
            response = self.llm_client.chat.completions.create(
                model=self.model_type,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=max_tokens
            )
            return response.choices[0].message.content
        except Exception as e:
            logging.error(f"Error querying LLM: {e}")
            return None