import dash
from dash import dcc, html, dash_table
import plotly.express as px
import pandas as pd
import os

# --- Data Loading ---
def load_data():
    """Loads the final results for visualization."""
    results_path = 'data/results/final_targets.csv'
    pca_path = 'data/processed/integrated_data.csv'
    
    if os.path.exists(results_path):
        final_targets = pd.read_csv(results_path)
    else:
        # Create a dummy dataframe if the file doesn't exist
        final_targets = pd.DataFrame({
            'gene': ['N/A'], 'FinalScore': [0], 'Confidence': [0], 'Mentions': [0]
        })

    if os.path.exists(pca_path):
        pca_data = pd.read_csv(pca_path)
    else:
        # Dummy PCA data
        pca_data = pd.DataFrame({
            'gene': ['N/A'], 'PC_1': [0], 'PC_2': [0]
        })
        
    return final_targets, pca_data

final_targets_df, pca_df = load_data()

# --- App Initialization ---
app = dash.Dash(__name__, external_stylesheets=['https://codepen.io/chriddyp/pen/bWLwgP.css'])
app.title = "Drug Discovery Dashboard"

# --- Layout Definition ---
app.layout = html.Div(children=[
    html.H1(children='AI-Driven Drug Discovery Dashboard', style={'textAlign': 'center'}),

    html.Div(children='''
        An overview of prioritized drug targets from the multi-agent pipeline.
    ''', style={'textAlign': 'center'}),

    # --- Top Ranked Targets Table ---
    html.H2("Top Ranked Targets", style={'marginTop': '20px'}),
    dash_table.DataTable(
        id='targets-table',
        columns=[{"name": i, "id": i} for i in final_targets_df.columns],
        data=final_targets_df.to_dict('records'),
        page_size=10,
        style_table={'overflowX': 'auto'},
        style_cell={
            'height': 'auto',
            'minWidth': '100px', 'width': '100px', 'maxWidth': '180px',
            'whiteSpace': 'normal'
        }
    ),

    # --- Visualizations Row ---
    html.Div(className='row', children=[
        # --- PCA Scatter Plot ---
        html.Div(className='six columns', children=[
            html.H2("PCA of Integrated Data"),
            dcc.Graph(
                id='pca-scatter-plot',
                figure=px.scatter(
                    pca_df, x='PC_1', y='PC_2', 
                    hover_name='gene',
                    title="PCA of Integrated Multi-Omics Data"
                )
            )
        ]),

        # --- Target Score Bar Chart ---
        html.Div(className='six columns', children=[
            html.H2("Final Target Scores"),
            dcc.Graph(
                id='target-score-chart',
                figure=px.bar(
                    final_targets_df.head(15),
                    x='gene', y='TargetScore', 
                    title="Validated Target Scores",
                    color='TargetScore',
                    labels={'gene': 'Gene', 'TargetScore': 'Final Score'}
                )
            )
        ])
    ], style={'marginTop': '20px'})
])

# --- Main Execution ---
if __name__ == '__main__':
    # To run the app, you would typically use a WSGI server like gunicorn
    # For development: python dashboard/app.py
    app.run(debug=True)