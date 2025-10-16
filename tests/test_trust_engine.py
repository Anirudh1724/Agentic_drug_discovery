"""Tests for the TrustGraduationEngine."""

import pytest
from src.autonomy.trust_engine import TrustGraduationEngine

@pytest.fixture
def trust_engine():
    """Provides a TrustGraduationEngine instance for testing."""
    return TrustGraduationEngine(agent_name="test_agent")

def test_initial_trust_level(trust_engine):
    """Tests that the initial trust level is set correctly."""
    assert trust_engine.trust_level == 0.5

def test_trust_increase_on_success(trust_engine):
    """Tests that trust increases on a successful action."""
    initial_trust = trust_engine.trust_level
    trust_engine.update_trust(success=True)
    assert trust_engine.trust_level > initial_trust

def test_trust_decrease_on_failure(trust_engine):
    """Tests that trust decreases on a failed action."""
    initial_trust = trust_engine.trust_level
    trust_engine.update_trust(success=False)
    assert trust_engine.trust_level < initial_trust

def test_autonomy_bounds(trust_engine):
    """Tests the mapping from trust level to autonomy bounds."""
    trust_engine.trust_level = 0.2
    assert trust_engine.get_autonomy_bounds() == "fully_supervised"
    trust_engine.trust_level = 0.6
    assert trust_engine.get_autonomy_bounds() == "human_in_the_loop"
    trust_engine.trust_level = 0.9
    assert trust_engine.get_autonomy_bounds() == "fully_autonomous"
