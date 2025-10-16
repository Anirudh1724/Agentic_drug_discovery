
#!/bin/bash

# This script runs the main drug discovery pipeline.

# Ensure the virtual environment is activated
if [ -d "venv" ]; then
    echo "Activating Python virtual environment..."
    source venv/bin/activate
else
    echo "Warning: Virtual environment 'venv' not found. Running with system Python."
fi

# Set the Python path to include the project's root directory
export PYTHONPATH=$(pwd)

# Run the main pipeline script
# You can specify a disease with the --disease flag
# Example: python src/orchestration/main.py --disease "Lung Cancer"

echo "Running the drug discovery pipeline..."
python src/orchestration/main.py

echo "Pipeline execution finished."
