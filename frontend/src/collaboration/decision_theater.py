import logging
from collections import defaultdict

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class DecisionTheater:
    """
    A simple in-memory message-passing system to simulate agent collaboration.
    Agents can post findings, and others can retrieve them to inform their own analysis.
    """
    def __init__(self):
        self.topics = defaultdict(list)
        self.agent_registry = {}

    def register_agent(self, agent):
        """
        Adds an agent to the theater, allowing it to participate in discussions.
        """
        logging.info(f"Registering agent: {agent.name}")
        self.agent_registry[agent.name] = agent

    def post_message(self, agent_name, topic, message):
        """
        An agent posts a message (e.g., a finding or a question) to a specific topic.

        Args:
            agent_name (str): The name of the agent posting the message.
            topic (str): The topic channel (e.g., 'potential_targets', 'validation_requests').
            message (dict): The content of the message.
        """
        logging.info(f"Agent {agent_name} posted to topic '{topic}': {message['summary']}")
        self.topics[topic].append({
            "sender": agent_name,
            "content": message
        })

    def get_messages(self, topic):
        """
        Retrieves all messages from a specific topic.

        Args:
            topic (str): The topic to retrieve messages from.

        Returns:
            list: A list of messages.
        """
        return self.topics.get(topic, [])

    def run_consensus_vote(self, topic, item_key):
        """
        Performs a simple consensus vote on items discussed in a topic.

        Args:
            topic (str): The topic containing the items to vote on.
            item_key (str): The dictionary key that identifies the item (e.g., 'gene_id').

        Returns:
            A dictionary with items and their vote counts.
        """
        logging.info(f"Running consensus vote on topic: {topic}")
        votes = defaultdict(int)
        messages = self.get_messages(topic)
        
        for msg in messages:
            # This assumes the message content has a list of items
            items = msg['content'].get(item_key, [])
            for item in items:
                votes[item] += 1
        
        sorted_votes = sorted(votes.items(), key=lambda x: x[1], reverse=True)
        logging.info(f"Consensus results: {sorted_votes}")
        return dict(sorted_votes)

if __name__ == '__main__':
    # Example Usage
    from src.agents.base_agent import BaseAgent

    # Dummy agent for demonstration
    class MockAgent(BaseAgent):
        def analyze(self, data): pass
        def communicate(self, message, recipient): pass
        def report(self): pass

    # 1. Initialize theater and agents
    theater = DecisionTheater()
    agent1 = MockAgent(name="Hunter_1")
    agent2 = MockAgent(name="Validator_1")
    theater.register_agent(agent1)
    theater.register_agent(agent2)

    # 2. Agents post their findings
    report1 = {"summary": "Found top targets A, B, C", "potential_targets": ["GENE_A", "GENE_B", "GENE_C"]}
    theater.post_message(agent_name=agent1.name, topic="potential_targets", message=report1)

    report2 = {"summary": "Validated targets A and C", "potential_targets": ["GENE_A", "GENE_C"]}
    theater.post_message(agent_name=agent2.name, topic="potential_targets", message=report2)

    # 3. Retrieve messages and see the discussion
    discussion = theater.get_messages("potential_targets")
    print("\nFull discussion on 'potential_targets':")
    import json
    print(json.dumps(discussion, indent=2))

    # 4. Run a consensus vote
    print("\nRunning consensus vote...")
    consensus = theater.run_consensus_vote(topic="potential_targets", item_key="potential_targets")
    print("\nConsensus results:")
    print(consensus)