"""Tests for the agents."""

import pytest
import pandas as pd
from src.agents.target_hunter import TargetHunterAgent

@pytest.fixture
def target_hunter_agent():
    """Provides a TargetHunterAgent instance for testing."""
    return TargetHunterAgent(name="Test Hunter", role="test", goal="test")

def test_target_hunter_execution(target_hunter_agent):
    """Tests the basic execution of the TargetHunterAgent."""
    # Create a dummy integrated_data dataframe
    data = {
        'variant_id': ['rs123', 'rs456'], 
        'p_value': [1e-9, 1e-5],
        'gene': ['GENE1', 'GENE2'],
        'log2fc': [2.0, -1.5]
    }
    integrated_data = pd.DataFrame(data)

    result = target_hunter_agent.execute_task(integrated_data)

    assert "top_targets" in result
    assert isinstance(result["top_targets"], list)
    assert len(result["top_targets"]) > 0
    # TODO: Add more specific assertions about the content of the results
