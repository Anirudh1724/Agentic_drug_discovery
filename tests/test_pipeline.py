
import pytest
import os
from src.orchestration.pipeline import run_pipeline

# Define the expected output file paths
INTEGRATED_DATA_PATH = "data/processed/integrated_data.csv"
FINAL_TARGETS_PATH = "data/results/final_targets.csv"

@pytest.fixture(scope="module", autouse=True)
def setup_and_teardown():
    """
    Fixture to run the pipeline once before tests and clean up after.
    """
    # --- Setup ---
    # Clean up old files before running the pipeline
    if os.path.exists(INTEGRATED_DATA_PATH):
        os.remove(INTEGRATED_DATA_PATH)
    if os.path.exists(FINAL_TARGETS_PATH):
        os.remove(FINAL_TARGETS_PATH)
    
    # Run the main pipeline function
    # This will generate the output files needed for the tests
    run_pipeline(disease_name="Breast Cancer")
    
    yield # This is where the tests will run
    
    # --- Teardown ---
    # Clean up the generated files after tests are done
    if os.path.exists(INTEGRATED_DATA_PATH):
        os.remove(INTEGRATED_DATA_PATH)
    if os.path.exists(FINAL_TARGETS_PATH):
        os.remove(FINAL_TARGETS_PATH)

def test_pipeline_runs_without_error():
    """
    This test implicitly passes if the setup fixture completes without raising an exception.
    It confirms that `run_pipeline()` is executable end-to-end.
    """
    assert True

def test_integrated_data_file_is_created():
    """
    Tests if the data integration step produces the expected output file.
    """
    assert os.path.exists(INTEGRATED_DATA_PATH), f"Expected output file not found: {INTEGRATED_DATA_PATH}"
    assert os.path.getsize(INTEGRATED_DATA_PATH) > 0, f"Output file is empty: {INTEGRATED_DATA_PATH}"

def test_final_targets_file_is_created():
    """
    Tests if the trust engine produces the final validated targets file.
    """
    assert os.path.exists(FINAL_TARGETS_PATH), f"Expected output file not found: {FINAL_TARGETS_PATH}"
    assert os.path.getsize(FINAL_TARGETS_PATH) > 0, f"Output file is empty: {FINAL_TARGETS_PATH}"

if __name__ == '__main__':
    # This allows running the tests with `python tests/test_pipeline.py`
    pytest.main([__file__])
