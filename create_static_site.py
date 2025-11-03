#!/usr/bin/env python3
"""
Create static version of Maharashtra Heritage Forts website
Simple approach using string replacement
"""

import os
import shutil
import json
import pandas as pd

def create_static_site():
    """Generate static site by copying and modifying files"""

    # Create output directory
    output_dir = 'docs'
    if os.path.exists(output_dir):
        shutil.rmtree(output_dir)
    os.makedirs(output_dir)

    # Copy static assets
    shutil.copytree('static', os.path.join(output_dir, 'static'))

    # Load and prepare forts data
    df = pd.read_csv('maharashtra-forts.csv')
    df['elevation_m'] = pd.to_numeric(df['elevation_m'], errors='coerce')
    df['latitude'] = pd.to_numeric(df['latitude'], errors='coerce')
    df['longitude'] = pd.to_numeric(df['longitude'], errors='coerce')
    df = df.dropna(subset=['latitude', 'longitude'])

    # Save forts data as JSON
    forts_json = df.to_json(orient='records')
    with open(os.path.join(output_dir, 'static', 'forts_data.json'), 'w') as f:
        f.write(forts_json)

    # Calculate summary data
    summary = {
        'total_forts': len(df),
        'districts': df['district'].nunique(),
        'fort_types': df['type'].value_counts().to_dict(),
        'elevation_max': int(df['elevation_m'].max()),
        'hill_forts_percent': round((df['type'].str.contains('Hill').sum() / len(df)) * 100, 1),
        'top_districts': df['district'].value_counts().head(10).to_dict()
    }

    # Create static HTML files
    create_static_html_files(output_dir, summary)

    # Create GitHub Pages config
    with open(os.path.join(output_dir, '.nojekyll'), 'w') as f:
        f.write('')

    print(f"✅ Static site created in '{output_dir}' directory")
    print("🌐 The site is ready for GitHub Pages deployment")

def create_static_html_files(output_dir, summary):
    """Create static HTML files"""

    # Base HTML template
    base_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    <link rel="stylesheet" href="static/css/style.css">
    {extra_head}
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark bg-primary">
        <div class="container">
            <a class="navbar-brand" href="index.html">
                <i class="fas fa-mountain"></i> Maharashtra Heritage Forts
            </a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarNav">
                <ul class="navbar-nav ms-auto">
                    <li class="nav-item"><a class="nav-link" href="index.html"><i class="fas fa-home"></i> Home</a></li>
                    <li class="nav-item"><a class="nav-link" href="maps.html"><i class="fas fa-map"></i> Interactive Maps</a></li>
                    <li class="nav-item"><a class="nav-link" href="analytics.html"><i class="fas fa-chart-bar"></i> Analytics</a></li>
                    <li class="nav-item"><a class="nav-link" href="explorer.html"><i class="fas fa-search"></i> Data Explorer</a></li>
                </ul>
            </div>
        </div>
    </nav>

    <main class="container-fluid py-4">
        {content}
    </main>

    <footer class="bg-dark text-light py-4 mt-5">
        <div class="container">
            <div class="row">
                <div class="col-md-6">
                    <h5><i class="fas fa-mountain"></i> Maharashtra Heritage Forts</h5>
                    <p>Interactive visualization and analysis of 346 heritage forts across Maharashtra</p>
                </div>
                <div class="col-md-6 text-md-end">
                    <p>🤖 Generated with <a href="https://claude.ai/code" target="_blank" class="text-info">Claude Code</a></p>
                    <p><small>Preserving history through technology</small></p>
                </div>
            </div>
        </div>
    </footer>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    <script src="static/js/script.js"></script>
    {extra_scripts}
</body>
</html>"""

    # Homepage content
    home_content = f"""
    <div class="container">
        <div class="row mb-5">
            <div class="col-12 text-center">
                <h1 class="display-4 text-primary">
                    <i class="fas fa-mountain"></i> Maharashtra Heritage Forts
                </h1>
                <p class="lead">Exploring the rich heritage and strategic locations of 346 historic forts across Maharashtra</p>
                <div class="mt-4">
                    <a href="maps.html" class="btn btn-primary btn-lg me-3">
                        <i class="fas fa-map"></i> Explore Maps
                    </a>
                    <a href="analytics.html" class="btn btn-outline-primary btn-lg">
                        <i class="fas fa-chart-bar"></i> View Analytics
                    </a>
                </div>
            </div>
        </div>

        <div class="row mb-5">
            <div class="col-12"><h2 class="text-center mb-4">Quick Statistics</h2></div>
            <div class="col-lg-3 col-md-6 mb-4">
                <div class="card bg-primary text-white h-100">
                    <div class="card-body text-center">
                        <i class="fas fa-fort-awesome fa-3x mb-3"></i>
                        <h3 class="card-title">{summary['total_forts']}</h3>
                        <p class="card-text">Total Heritage Forts</p>
                    </div>
                </div>
            </div>
            <div class="col-lg-3 col-md-6 mb-4">
                <div class="card bg-success text-white h-100">
                    <div class="card-body text-center">
                        <i class="fas fa-map-marked-alt fa-3x mb-3"></i>
                        <h3 class="card-title">{summary['districts']}</h3>
                        <p class="card-text">Districts Covered</p>
                    </div>
                </div>
            </div>
            <div class="col-lg-3 col-md-6 mb-4">
                <div class="card bg-warning text-dark h-100">
                    <div class="card-body text-center">
                        <i class="fas fa-mountain fa-3x mb-3"></i>
                        <h3 class="card-title">{summary['elevation_max']}m</h3>
                        <p class="card-text">Highest Elevation</p>
                    </div>
                </div>
            </div>
            <div class="col-lg-3 col-md-6 mb-4">
                <div class="card bg-info text-white h-100">
                    <div class="card-body text-center">
                        <i class="fas fa-shield-alt fa-3x mb-3"></i>
                        <h3 class="card-title">{summary['hill_forts_percent']}%</h3>
                        <p class="card-text">Hill Forts</p>
                    </div>
                </div>
            </div>
        </div>

        <div class="row mb-5">
            <div class="col-12"><h2 class="text-center mb-4">Project Features</h2></div>
            <div class="col-md-4 mb-4">
                <div class="card h-100">
                    <div class="card-body text-center">
                        <i class="fas fa-map-marked-alt fa-3x text-primary mb-3"></i>
                        <h5 class="card-title">Interactive Maps</h5>
                        <p class="card-text">Explore forts through multiple interactive maps including elevation heatmaps, trek difficulty zones, and fort type distributions.</p>
                        <a href="maps.html" class="btn btn-primary">View Maps</a>
                    </div>
                </div>
            </div>
            <div class="col-md-4 mb-4">
                <div class="card h-100">
                    <div class="card-body text-center">
                        <i class="fas fa-chart-line fa-3x text-success mb-3"></i>
                        <h5 class="card-title">Data Analytics</h5>
                        <p class="card-text">Comprehensive analytics including spatial clustering, elevation analysis, and district-wise distributions with interactive charts.</p>
                        <a href="analytics.html" class="btn btn-success">View Analytics</a>
                    </div>
                </div>
            </div>
            <div class="col-md-4 mb-4">
                <div class="card h-100">
                    <div class="card-body text-center">
                        <i class="fas fa-search fa-3x text-info mb-3"></i>
                        <h5 class="card-title">Data Explorer</h5>
                        <p class="card-text">Search, filter, and explore the complete database of Maharashtra heritage forts with advanced filtering options.</p>
                        <a href="explorer.html" class="btn btn-info">Explore Data</a>
                    </div>
                </div>
            </div>
        </div>
    </div>
    """

    # Maps page content
    maps_content = """
    <div class="container-fluid">
        <div class="row">
            <div class="col-12 text-center mb-4">
                <h1><i class="fas fa-map"></i> Interactive Maps</h1>
                <p class="lead">Explore Maharashtra's heritage forts through multiple interactive visualizations</p>
            </div>
        </div>

        <div class="row">
            <div class="col-12">
                <ul class="nav nav-pills nav-fill mb-4" id="mapTabs" role="tablist">
                    <li class="nav-item" role="presentation">
                        <button class="nav-link active" id="main-tab" data-bs-toggle="pill" data-bs-target="#main-map" type="button" role="tab">
                            <i class="fas fa-map-marked-alt"></i> Main Map
                        </button>
                    </li>
                    <li class="nav-item" role="presentation">
                        <button class="nav-link" id="elevation-tab" data-bs-toggle="pill" data-bs-target="#elevation-map" type="button" role="tab">
                            <i class="fas fa-mountain"></i> Elevation Heatmap
                        </button>
                    </li>
                    <li class="nav-item" role="presentation">
                        <button class="nav-link" id="difficulty-tab" data-bs-toggle="pill" data-bs-target="#difficulty-map" type="button" role="tab">
                            <i class="fas fa-hiking"></i> Trek Difficulty
                        </button>
                    </li>
                    <li class="nav-item" role="presentation">
                        <button class="nav-link" id="types-tab" data-bs-toggle="pill" data-bs-target="#types-map" type="button" role="tab">
                            <i class="fas fa-layer-group"></i> Fort Types
                        </button>
                    </li>
                    <li class="nav-item" role="presentation">
                        <button class="nav-link" id="clusters-tab" data-bs-toggle="pill" data-bs-target="#clusters-map" type="button" role="tab">
                            <i class="fas fa-project-diagram"></i> Spatial Clusters
                        </button>
                    </li>
                </ul>
            </div>
        </div>

        <div class="tab-content" id="mapTabContent">
            <div class="tab-pane fade show active" id="main-map" role="tabpanel">
                <div class="card">
                    <div class="card-header">
                        <h5 class="card-title mb-0"><i class="fas fa-map-marked-alt"></i> Complete Fort Map with Interactive Layers</h5>
                    </div>
                    <div class="card-body p-0">
                        <div class="alert alert-info mx-3 mt-3">
                            <strong>Instructions:</strong> Use the layer controls on the map to toggle different fort types. Click on markers for detailed information.
                        </div>
                        <iframe src="static/maps/main_interactive_map.html" width="100%" height="600" frameborder="0"></iframe>
                    </div>
                </div>
            </div>

            <div class="tab-pane fade" id="elevation-map" role="tabpanel">
                <div class="card">
                    <div class="card-header">
                        <h5 class="card-title mb-0"><i class="fas fa-mountain"></i> Elevation Heatmap</h5>
                    </div>
                    <div class="card-body p-0">
                        <div class="alert alert-success mx-3 mt-3">
                            <strong>Visualization:</strong> Heat intensity represents elevation levels. Red areas indicate higher elevations.
                        </div>
                        <iframe src="static/maps/elevation_heatmap.html" width="100%" height="600" frameborder="0"></iframe>
                    </div>
                </div>
            </div>

            <div class="tab-pane fade" id="difficulty-map" role="tabpanel">
                <div class="card">
                    <div class="card-header">
                        <h5 class="card-title mb-0"><i class="fas fa-hiking"></i> Trek Difficulty Zones</h5>
                    </div>
                    <div class="card-body p-0">
                        <div class="alert alert-warning mx-3 mt-3">
                            <strong>Legend:</strong> Green = Easy treks, Orange = Medium difficulty, Red = Hard treks.
                        </div>
                        <iframe src="static/maps/trek_difficulty_map.html" width="100%" height="600" frameborder="0"></iframe>
                    </div>
                </div>
            </div>

            <div class="tab-pane fade" id="types-map" role="tabpanel">
                <div class="card">
                    <div class="card-header">
                        <h5 class="card-title mb-0"><i class="fas fa-layer-group"></i> Fort Type Distribution</h5>
                    </div>
                    <div class="card-body p-0">
                        <div class="alert alert-primary mx-3 mt-3">
                            <strong>Categories:</strong> Green = Hill Forts, Blue = Sea Forts, Orange = Land Forts.
                        </div>
                        <iframe src="static/maps/fort_type_distribution_map.html" width="100%" height="600" frameborder="0"></iframe>
                    </div>
                </div>
            </div>

            <div class="tab-pane fade" id="clusters-map" role="tabpanel">
                <div class="card">
                    <div class="card-header">
                        <h5 class="card-title mb-0"><i class="fas fa-project-diagram"></i> Spatial Clustering Analysis</h5>
                    </div>
                    <div class="card-body p-0">
                        <div class="alert alert-info mx-3 mt-3">
                            <strong>Analysis:</strong> K-means clustering identifies 6 geographic concentration zones.
                        </div>
                        <iframe src="static/maps/cluster_analysis_map.html" width="100%" height="600" frameborder="0"></iframe>
                    </div>
                </div>
            </div>
        </div>
    </div>
    """

    # Analytics page content
    analytics_content = """
    <div class="container-fluid">
        <div class="row">
            <div class="col-12 text-center mb-4">
                <h1><i class="fas fa-chart-bar"></i> Analytics Dashboard</h1>
                <p class="lead">Comprehensive statistical analysis and visualizations of Maharashtra heritage forts</p>
            </div>
        </div>

        <div class="row">
            <div class="col-md-6 mb-4">
                <div class="card">
                    <div class="card-header">
                        <h5 class="card-title mb-0"><i class="fas fa-chart-pie"></i> Fort Types Distribution</h5>
                    </div>
                    <div class="card-body p-0">
                        <iframe src="static/charts/fort_types_pie.html" width="100%" height="500" frameborder="0"></iframe>
                    </div>
                </div>
            </div>

            <div class="col-md-6 mb-4">
                <div class="card">
                    <div class="card-header">
                        <h5 class="card-title mb-0"><i class="fas fa-hiking"></i> Trek Difficulty Distribution</h5>
                    </div>
                    <div class="card-body p-0">
                        <iframe src="static/charts/trek_difficulty.html" width="100%" height="500" frameborder="0"></iframe>
                    </div>
                </div>
            </div>

            <div class="col-12 mb-4">
                <div class="card">
                    <div class="card-header">
                        <h5 class="card-title mb-0"><i class="fas fa-map-marked-alt"></i> District-wise Fort Distribution</h5>
                    </div>
                    <div class="card-body p-0">
                        <iframe src="static/charts/districts_distribution.html" width="100%" height="600" frameborder="0"></iframe>
                    </div>
                </div>
            </div>

            <div class="col-md-6 mb-4">
                <div class="card">
                    <div class="card-header">
                        <h5 class="card-title mb-0"><i class="fas fa-mountain"></i> Elevation Distribution</h5>
                    </div>
                    <div class="card-body p-0">
                        <iframe src="static/charts/elevation_histogram.html" width="100%" height="500" frameborder="0"></iframe>
                    </div>
                </div>
            </div>

            <div class="col-md-6 mb-4">
                <div class="card">
                    <div class="card-header">
                        <h5 class="card-title mb-0"><i class="fas fa-layer-group"></i> Elevation by Fort Type</h5>
                    </div>
                    <div class="card-body p-0">
                        <iframe src="static/charts/elevation_by_type.html" width="100%" height="500" frameborder="0"></iframe>
                    </div>
                </div>
            </div>
        </div>
    </div>
    """

    # Explorer page content
    explorer_content = """
    <div class="container-fluid">
        <div class="row">
            <div class="col-12 text-center mb-4">
                <h1><i class="fas fa-search"></i> Data Explorer</h1>
                <p class="lead">Search, filter, and explore the complete database of Maharashtra heritage forts</p>
            </div>
        </div>

        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-header">
                        <h5 class="card-title mb-0"><i class="fas fa-table"></i> Interactive Data Table</h5>
                    </div>
                    <div class="card-body">
                        <div class="alert alert-info">
                            <strong>Note:</strong> This page requires JavaScript to load the interactive data table.
                            The complete dataset of 346 forts is available for exploration with search and filter capabilities.
                        </div>
                        <div id="dataTableContainer">
                            <p>Loading fort data...</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
    // Load forts data and create simple table
    fetch('static/forts_data.json')
        .then(response => response.json())
        .then(data => {
            const container = document.getElementById('dataTableContainer');
            let html = `
                <div class="table-responsive">
                    <table class="table table-striped table-hover">
                        <thead class="table-dark">
                            <tr>
                                <th>Name</th>
                                <th>District</th>
                                <th>Type</th>
                                <th>Elevation (m)</th>
                                <th>Trek Difficulty</th>
                                <th>Condition</th>
                            </tr>
                        </thead>
                        <tbody>
            `;

            data.forEach(fort => {
                html += `
                    <tr>
                        <td><strong>${fort.name}</strong></td>
                        <td>${fort.district}</td>
                        <td>${fort.type}</td>
                        <td>${fort.elevation_m || 'N/A'}</td>
                        <td><span class="badge bg-${fort.trek_difficulty === 'Easy' ? 'success' : fort.trek_difficulty === 'Medium' ? 'warning' : 'danger'}">${fort.trek_difficulty}</span></td>
                        <td>${fort.current_condition}</td>
                    </tr>
                `;
            });

            html += `
                        </tbody>
                    </table>
                </div>
                <p class="mt-3 text-muted">Showing ${data.length} heritage forts across Maharashtra</p>
            `;

            container.innerHTML = html;
        })
        .catch(error => {
            console.error('Error loading data:', error);
            document.getElementById('dataTableContainer').innerHTML = '<div class="alert alert-danger">Error loading fort data.</div>';
        });
    </script>
    """

    # Create HTML files
    pages = [
        ('index.html', 'Home - Maharashtra Heritage Forts', home_content, ''),
        ('maps.html', 'Interactive Maps - Maharashtra Heritage Forts', maps_content, ''),
        ('analytics.html', 'Analytics Dashboard - Maharashtra Heritage Forts', analytics_content, ''),
        ('explorer.html', 'Data Explorer - Maharashtra Heritage Forts', explorer_content, '')
    ]

    for filename, title, content, extra_scripts in pages:
        html = base_html.format(
            title=title,
            content=content,
            extra_head='',
            extra_scripts=extra_scripts
        )

        with open(os.path.join(output_dir, filename), 'w', encoding='utf-8') as f:
            f.write(html)

if __name__ == '__main__':
    create_static_site()