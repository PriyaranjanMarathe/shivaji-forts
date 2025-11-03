#!/usr/bin/env python3
"""
Maharashtra Heritage Forts Web Application
Flask application for serving the interactive maps and analytics
"""

from flask import Flask, render_template, send_from_directory
import pandas as pd
import json
import os

app = Flask(__name__)

# Load the data summary
def load_data_summary():
    """Load and return the data summary"""
    try:
        df = pd.read_csv('maharashtra-forts.csv')

        # Clean data similar to data_analysis.py
        df['elevation_m'] = pd.to_numeric(df['elevation_m'], errors='coerce')
        df['latitude'] = pd.to_numeric(df['latitude'], errors='coerce')
        df['longitude'] = pd.to_numeric(df['longitude'], errors='coerce')
        df = df.dropna(subset=['latitude', 'longitude'])

        def convert_numpy_types(obj):
            if hasattr(obj, 'item'):
                return obj.item()
            elif isinstance(obj, dict):
                return {k: convert_numpy_types(v) for k, v in obj.items()}
            else:
                return obj

        summary = {
            'total_forts': int(len(df)),
            'districts': int(df['district'].nunique()),
            'fort_types': convert_numpy_types(df['type'].value_counts().to_dict()),
            'elevation_stats': {
                'min': float(df['elevation_m'].min()),
                'max': float(df['elevation_m'].max()),
                'mean': round(float(df['elevation_m'].mean()), 2),
                'median': float(df['elevation_m'].median())
            },
            'top_districts': convert_numpy_types(df['district'].value_counts().head(10).to_dict())
        }

        return summary
    except Exception as e:
        print(f"Error loading data: {e}")
        return {}

@app.route('/')
def index():
    """Homepage with project overview and quick stats"""
    summary = load_data_summary()
    return render_template('index.html', summary=summary)

@app.route('/maps')
def maps():
    """Interactive maps page"""
    return render_template('maps.html')

@app.route('/analytics')
def analytics():
    """Analytics dashboard"""
    return render_template('analytics.html')

@app.route('/explorer')
def explorer():
    """Data explorer page"""
    return render_template('explorer.html')

@app.route('/map/<map_name>')
def serve_map(map_name):
    """Serve individual map files"""
    return send_from_directory('static/maps', f'{map_name}.html')

@app.route('/chart/<chart_name>')
def serve_chart(chart_name):
    """Serve individual chart files"""
    return send_from_directory('static/charts', f'{chart_name}.html')

@app.route('/api/forts')
def api_forts():
    """API endpoint to get all forts data"""
    try:
        df = pd.read_csv('maharashtra-forts.csv')
        # Clean the data
        df['elevation_m'] = pd.to_numeric(df['elevation_m'], errors='coerce')
        df['latitude'] = pd.to_numeric(df['latitude'], errors='coerce')
        df['longitude'] = pd.to_numeric(df['longitude'], errors='coerce')
        df = df.dropna(subset=['latitude', 'longitude'])

        # Convert to JSON
        return df.to_json(orient='records')
    except Exception as e:
        return json.dumps({'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)