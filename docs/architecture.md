# Architecture

This document outlines the architecture of the Guided Swarm Drug Discovery system.

## Core Components

- **Orchestration (pipeline.py):** The main entry point and coordinator of the workflow.
- **Agents (agents/):** A collection of specialized agents, each with a specific role (e.g., Target Hunter, Validation Sentinel).
- **Data Modules (data_acquisition/, preprocessing/, analysis/):** Modules for handling data loading, integration, and analysis.
- **Human-in-the-Loop Mechanisms:**
    - **Trust Graduation Engine (autonomy/trust_engine.py):** Dynamically adjusts agent autonomy based on performance.
    - **Preemptive Explainer (explainability/preemptive_explainer.py):** Provides transparency into agent actions.
    - **Collaborative Decision Theater (collaboration/decision_theater.py):** A forum for resolving disagreements and making key decisions.
- **Validation (validation/prediction_tracker.py):** A system for logging and validating agent predictions against ground truth.
- **Dashboard (dashboard/):** A web-based interface for visualizing results and interacting with the system.

## Data Flow

1. **Data Acquisition:** Raw data (GWAS, expression, etc.) is loaded.
2. **Preprocessing:** Data is cleaned and integrated.
3. **Analysis:** Agents process the data to identify targets, design molecules, etc.
4. **Validation:** Agent predictions are logged and can be validated.
5. **Orchestration:** The pipeline manages the flow of data and control between components.

## Agent Interaction

- Agents operate with a degree of autonomy determined by the Trust Graduation Engine.
- When conflicts or critical decisions arise, they can be resolved in the Collaborative Decision Theater.
- All significant actions are explained by the Preemptive Explainer.

TODO: Add a more detailed diagram of the architecture.
