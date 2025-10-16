
# Methodology

This document outlines the technical methodology of the Guided Swarm Drug Discovery pipeline.

## 1. System Architecture

The system is a multi-agent pipeline designed to identify and prioritize novel drug targets from heterogeneous biological data. The architecture is modular, consisting of data acquisition, preprocessing, agent-based analysis, and an autonomous trust engine.

## 2. Multi-Omics Data Integration

We integrate three primary types of data:

- **Gene Expression (TCGA):** RNA-seq data provides insights into which genes are over or under-expressed in tumor samples compared to normal tissue.
- **Genome-Wide Association Studies (GWAS):** Summary statistics link genetic variants (SNPs) to disease risk, helping to implicate genes in disease pathology.
- **Protein-Protein Interaction (PPI) Networks:** Data from STRING-DB provides the context of biological pathways and functional modules.

The integration process involves:
1.  Loading each dataset using the specialized data loaders.
2.  Aligning data on a common gene identifier.
3.  Creating a unified feature matrix where each row is a gene and columns represent different data modalities (expression values, GWAS p-values, network metrics).

## 3. Agent Collaboration Strategy

The pipeline employs a swarm of specialized AI agents that collaborate to analyze the data. Each agent has a distinct role:

- **TargetHunterAgent:** Performs the initial analysis, scoring genes based on a weighted combination of evidence from expression, GWAS, and network data.
- **ValidatorAgent:** Cross-references the high-priority targets against orthogonal data sources, such as literature and known pathway databases, to validate the findings.
- **ExplainerAgent:** Generates human-readable explanations for why a target was prioritized, using techniques like SHAP to determine feature importance.

Collaboration is simulated via a `DecisionTheater`, an in-memory message bus where agents can post their findings and read the reports of others.

## 4. Trust Engine Logic

A key innovation is the `TrustEngine`, which ensures the reliability of the final output. Its logic is as follows:

1.  **Collect Agent Reports:** The engine gathers the final reports from all participating agents.
2.  **Compute Consensus:** It calculates a consensus score for each potential target. A simple approach is to average the scores from different agents for the same target. The number of agents that identified a target (`Mentions`) is also tracked.
3.  **Apply Confidence Weighting:** A confidence score is computed, often based on the number of mentions or the pre-defined trust level of the reporting agents. This score is used to adjust the consensus score, resulting in a `FinalScore`.
    
    The formula used is a simplified weighted average:
    
    `FinalScore = ConsensusScore * (1 + Confidence) / 2`

4.  **Reject Low-Trust Results:** The engine filters out any targets where the `FinalScore` is below a pre-defined cutoff (e.g., 0.5), ensuring that only high-confidence results are passed to the user.

## 5. Mathematical Equations for Scoring

The `TargetScorer` uses several formulas to derive a unified score.

### a. GWAS Score

The p-value from GWAS is converted to a score using the negative log10 transform:

`GWASScore = -log10(p_value)`

This value is then normalized to a [0, 1] scale.

### b. Network Score

Network centrality is used as a proxy for a gene's importance in the biological network. We combine degree and betweenness centrality:

`NetworkScore = (DegreeCentrality + BetweennessCentrality) / 2`

This score is also normalized.

### c. Unified Target Score

The final `TargetScore` is a weighted sum of the individual evidence scores:

`TargetScore = (w_exp * ExpressionScore) + (w_gwas * GWASScore) + (w_net * NetworkScore)`

Where `w_exp`, `w_gwas`, and `w_net` are the weights defined for each data type.
