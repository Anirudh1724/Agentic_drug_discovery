
from flask import Flask, request, jsonify
import json
import os
from threading import Thread
import sys

# Add the frontend directory to the Python path
sys.path.append(os.path.abspath('frontend'))

from src.orchestration.pipeline import run_pipeline

app = Flask(__name__)

# --- State Management ---
# In a production app, you'd use a more robust solution like Redis or a database
pipeline_status = {"status": "idle", "results": None}

# --- API Endpoints ---

@app.route('/run_pipeline', methods=['POST'])
def start_pipeline():
    """Starts the drug discovery pipeline in a background thread."""
    global pipeline_status
    if pipeline_status["status"] == "running":
        return jsonify({"message": "Pipeline is already running."}), 409

    disease = request.json.get("disease", "Breast Cancer")
    pipeline_status["status"] = "running"
    pipeline_status["results"] = None

    def pipeline_task(disease_name):
        global pipeline_status
        try:
            results = run_pipeline(disease_name)
            pipeline_status["results"] = results
            pipeline_status["status"] = "completed"
        except Exception as e:
            pipeline_status["status"] = "failed"
            pipeline_status["error"] = str(e)

    thread = Thread(target=pipeline_task, args=(disease,))
    thread.start()

    return jsonify({"message": f"Pipeline started for {disease}."}), 202

@app.route('/get_results', methods=['GET'])
def get_results():
    """Returns the status and results of the pipeline."""
    return jsonify(pipeline_status)

@app.route('/get_latest_results', methods=['GET'])
def get_latest_results():
    """Returns the latest results from the JSON file."""
    results_path = 'data/results/pipeline_results.json'
    if os.path.exists(results_path):
        with open(results_path, 'r') as f:
            results = json.load(f)
        return jsonify(results)
    else:
        return jsonify({"message": "No results found."}), 404


if __name__ == '__main__':
    app.run(debug=True, port=5001) # Running on a different port to avoid conflicts
