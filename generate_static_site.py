#!/usr/bin/env python3
"""
Generate static version of the Maharashtra Heritage Forts website
This script creates a static version suitable for GitHub Pages deployment
"""

import os
import shutil
import json
from pathlib import Path
from jinja2 import Environment, FileSystemLoader
import pandas as pd

def create_static_site():
    """Generate static HTML files from templates"""

    # Create output directory
    output_dir = 'docs'
    if os.path.exists(output_dir):
        shutil.rmtree(output_dir)
    os.makedirs(output_dir)

    # Copy static assets
    shutil.copytree('static', os.path.join(output_dir, 'static'))

    # Load data for templates
    df = pd.read_csv('maharashtra-forts.csv')

    # Clean data
    df['elevation_m'] = pd.to_numeric(df['elevation_m'], errors='coerce')
    df['latitude'] = pd.to_numeric(df['latitude'], errors='coerce')
    df['longitude'] = pd.to_numeric(df['longitude'], errors='coerce')
    df = df.dropna(subset=['latitude', 'longitude'])

    # Generate summary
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

    # Save forts data as JSON for the explorer page
    forts_json = df.to_json(orient='records')
    with open(os.path.join(output_dir, 'static', 'forts_data.json'), 'w') as f:
        f.write(forts_json)

    # Setup Jinja2 environment
    env = Environment(loader=FileSystemLoader('templates'))

    # Generate pages
    pages = [
        ('index.html', 'index.html', {'summary': summary}),
        ('maps.html', 'maps.html', {}),
        ('analytics.html', 'analytics.html', {}),
        ('explorer.html', 'explorer.html', {})
    ]

    for template_name, output_name, context in pages:
        template = env.get_template(template_name)
        html_content = template.render(**context)

        # Fix URLs for static site
        html_content = html_content.replace("{{ url_for('serve_map', map_name='", "static/maps/")
        html_content = html_content.replace("') }}", ".html")
        html_content = html_content.replace("{{ url_for('serve_chart', chart_name='", "static/charts/")
        html_content = html_content.replace("{{ url_for('static', filename='", "static/")
        html_content = html_content.replace("{{ url_for('index') }}", "index.html")
        html_content = html_content.replace("{{ url_for('maps') }}", "maps.html")
        html_content = html_content.replace("{{ url_for('analytics') }}", "analytics.html")
        html_content = html_content.replace("{{ url_for('explorer') }}", "explorer.html")

        # Update API endpoint for static version
        html_content = html_content.replace("'/api/forts'", "'static/forts_data.json'")

        with open(os.path.join(output_dir, output_name), 'w', encoding='utf-8') as f:
            f.write(html_content)

    print(f"✅ Static site generated in '{output_dir}' directory")
    print("📁 Files created:")
    for root, dirs, files in os.walk(output_dir):
        level = root.replace(output_dir, '').count(os.sep)
        indent = ' ' * 2 * level
        print(f"{indent}{os.path.basename(root)}/")
        subindent = ' ' * 2 * (level + 1)
        for file in files[:5]:  # Show first 5 files
            print(f"{subindent}{file}")
        if len(files) > 5:
            print(f"{subindent}... and {len(files) - 5} more files")

def create_github_pages_config():
    """Create GitHub Pages configuration files"""

    # Create .nojekyll file to bypass Jekyll processing
    with open('docs/.nojekyll', 'w') as f:
        f.write('')

    # Create README for docs folder
    readme_content = """# Maharashtra Heritage Forts - Static Site

This directory contains the static version of the Maharashtra Heritage Forts web application, generated for GitHub Pages deployment.

## Files Structure:
- `index.html` - Homepage
- `maps.html` - Interactive maps page
- `analytics.html` - Analytics dashboard
- `explorer.html` - Data explorer
- `static/` - CSS, JS, maps, and charts
- `static/forts_data.json` - Complete forts database

This site is automatically generated from the Flask application templates.
"""

    with open('docs/README.md', 'w') as f:
        f.write(readme_content)

    print("✅ GitHub Pages configuration created")

if __name__ == '__main__':
    create_static_site()
    create_github_pages_config()