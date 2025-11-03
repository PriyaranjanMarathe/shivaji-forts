#!/usr/bin/env python3
"""
Maharashtra Heritage Forts Data Analysis and Preparation
Author: Claude Code
Description: Comprehensive data analysis and visualization for Maharashtra heritage forts
"""

import pandas as pd
import numpy as np
import folium
from folium.plugins import HeatMap, MarkerCluster
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.offline as pyo
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from scipy.spatial.distance import pdist, squareform
import seaborn as sns
import matplotlib.pyplot as plt
import json
import os
from pathlib import Path

class MaharashtraFortsAnalyzer:
    """Main class for analyzing Maharashtra forts data"""

    def __init__(self, csv_file):
        self.csv_file = csv_file
        self.df = None
        self.cleaned_df = None
        self.output_dir = "static/maps"
        self.ensure_directories()

    def ensure_directories(self):
        """Create necessary directories"""
        os.makedirs(self.output_dir, exist_ok=True)
        os.makedirs("static/css", exist_ok=True)
        os.makedirs("static/js", exist_ok=True)
        os.makedirs("templates", exist_ok=True)

    def load_and_clean_data(self):
        """Load CSV data and perform initial cleaning"""
        print("Loading data from CSV...")
        self.df = pd.read_csv(self.csv_file)

        print(f"Loaded {len(self.df)} fort records")
        print(f"Columns: {list(self.df.columns)}")

        # Create a copy for cleaning
        self.cleaned_df = self.df.copy()

        # Clean elevation data
        self.cleaned_df['elevation_m'] = pd.to_numeric(self.cleaned_df['elevation_m'], errors='coerce')

        # Clean coordinates
        self.cleaned_df['latitude'] = pd.to_numeric(self.cleaned_df['latitude'], errors='coerce')
        self.cleaned_df['longitude'] = pd.to_numeric(self.cleaned_df['longitude'], errors='coerce')

        # Fill missing trek time with median
        self.cleaned_df['trek_time_hours'] = pd.to_numeric(self.cleaned_df['trek_time_hours'], errors='coerce')
        median_trek_time = self.cleaned_df['trek_time_hours'].median()
        self.cleaned_df['trek_time_hours'] = self.cleaned_df['trek_time_hours'].fillna(median_trek_time)

        # Clean trek difficulty
        def clean_difficulty(difficulty):
            if pd.isna(difficulty):
                return 'Medium'
            difficulty = str(difficulty).strip()
            if 'Easy' in difficulty or 'easy' in difficulty:
                return 'Easy'
            elif 'Medium' in difficulty or 'Moderate' in difficulty or 'medium' in difficulty:
                return 'Medium'
            elif 'Hard' in difficulty or 'Difficult' in difficulty or 'hard' in difficulty:
                return 'Hard'
            else:
                return 'Medium'  # Default for any unrecognized values

        self.cleaned_df['trek_difficulty'] = self.cleaned_df['trek_difficulty'].apply(clean_difficulty)

        # Clean ASI protection status
        self.cleaned_df['asi_protected'] = self.cleaned_df['asi_protected'].map({
            'TRUE': True,
            'FALSE': False,
            True: True,
            False: False
        }).fillna(False)

        # Remove rows with missing coordinates
        initial_count = len(self.cleaned_df)
        self.cleaned_df = self.cleaned_df.dropna(subset=['latitude', 'longitude'])
        final_count = len(self.cleaned_df)

        print(f"Removed {initial_count - final_count} records with missing coordinates")
        print(f"Final dataset: {final_count} fort records")

        return self.cleaned_df

    def get_data_summary(self):
        """Generate comprehensive data summary"""
        if self.cleaned_df is None:
            self.load_and_clean_data()

        # Convert numpy types to native Python types for JSON serialization
        def convert_numpy_types(obj):
            if hasattr(obj, 'item'):
                return obj.item()
            elif isinstance(obj, dict):
                return {k: convert_numpy_types(v) for k, v in obj.items()}
            else:
                return obj

        summary = {
            'total_forts': int(len(self.cleaned_df)),
            'districts': int(self.cleaned_df['district'].nunique()),
            'fort_types': convert_numpy_types(self.cleaned_df['type'].value_counts().to_dict()),
            'trek_difficulty': convert_numpy_types(self.cleaned_df['trek_difficulty'].value_counts().to_dict()),
            'conditions': convert_numpy_types(self.cleaned_df['current_condition'].value_counts().to_dict()),
            'asi_protected_count': int(self.cleaned_df['asi_protected'].sum()),
            'elevation_stats': {
                'min': float(self.cleaned_df['elevation_m'].min()),
                'max': float(self.cleaned_df['elevation_m'].max()),
                'mean': round(float(self.cleaned_df['elevation_m'].mean()), 2),
                'median': float(self.cleaned_df['elevation_m'].median())
            },
            'top_districts': convert_numpy_types(self.cleaned_df['district'].value_counts().head(10).to_dict())
        }

        return summary

    def create_main_interactive_map(self):
        """Create the main interactive map with all forts"""
        print("Creating main interactive map...")

        if self.cleaned_df is None:
            self.load_and_clean_data()

        # Center map on Maharashtra
        maharashtra_coords = [19.7515, 75.7139]
        m = folium.Map(
            location=maharashtra_coords,
            zoom_start=7,
            tiles='OpenStreetMap'
        )

        # Color mapping for fort types
        fort_type_colors = {
            'Giri Durg (Hill Fort)': 'green',
            'Jal Durg (Sea Fort)': 'blue',
            'Bhuikot (Land Fort)': 'orange',
            'Van Durg (Forest Fort)': 'darkgreen'
        }

        # Create feature groups for each fort type
        fort_groups = {}
        for fort_type in fort_type_colors.keys():
            fort_groups[fort_type] = folium.FeatureGroup(name=fort_type)

        # Add markers for each fort
        for idx, fort in self.cleaned_df.iterrows():
            # Get fort type and color
            fort_type = fort['type']
            color = fort_type_colors.get(fort_type, 'gray')

            # Create popup content
            popup_content = f"""
            <div style="width: 300px;">
                <h4><b>{fort['name']}</b></h4>
                <p><b>Type:</b> {fort['type']}</p>
                <p><b>District:</b> {fort['district']}</p>
                <p><b>Elevation:</b> {fort['elevation_m']}m</p>
                <p><b>Trek Difficulty:</b> {fort['trek_difficulty']}</p>
                <p><b>Trek Time:</b> {fort['trek_time_hours']} hours</p>
                <p><b>Best Season:</b> {fort['best_season']}</p>
                <p><b>Current Condition:</b> {fort['current_condition']}</p>
                <p><b>ASI Protected:</b> {'Yes' if fort['asi_protected'] else 'No'}</p>
                {f"<p><b>Key Events:</b> {fort['key_events']}</p>" if pd.notna(fort['key_events']) else ""}
            </div>
            """

            # Add marker to appropriate group
            folium.Marker(
                location=[fort['latitude'], fort['longitude']],
                popup=folium.Popup(popup_content, max_width=350),
                tooltip=f"{fort['name']} ({fort['type']})",
                icon=folium.Icon(color=color, icon='info-sign')
            ).add_to(fort_groups[fort_type])

        # Add all groups to map
        for group in fort_groups.values():
            group.add_to(m)

        # Add layer control
        folium.LayerControl().add_to(m)

        # Add a custom legend
        legend_html = """
        <div style="position: fixed;
                    bottom: 50px; left: 50px; width: 200px; height: 120px;
                    background-color: white; border:2px solid grey; z-index:9999;
                    font-size:14px; padding: 10px">
        <b>Fort Types</b><br>
        <i class="fa fa-map-marker" style="color:green"></i> Hill Fort (Giri Durg)<br>
        <i class="fa fa-map-marker" style="color:blue"></i> Sea Fort (Jal Durg)<br>
        <i class="fa fa-map-marker" style="color:orange"></i> Land Fort (Bhuikot)<br>
        <i class="fa fa-map-marker" style="color:darkgreen"></i> Forest Fort (Van Durg)
        </div>
        """
        m.get_root().html.add_child(folium.Element(legend_html))

        # Save map
        map_file = os.path.join(self.output_dir, "main_interactive_map.html")
        m.save(map_file)
        print(f"Main interactive map saved to {map_file}")

        return m

    def create_elevation_heatmap(self):
        """Create elevation heatmap of forts"""
        print("Creating elevation heatmap...")

        if self.cleaned_df is None:
            self.load_and_clean_data()

        # Center map on Maharashtra
        maharashtra_coords = [19.7515, 75.7139]
        m = folium.Map(
            location=maharashtra_coords,
            zoom_start=7,
            tiles='OpenStreetMap'
        )

        # Prepare heat data with elevation as weight
        heat_data = []
        for idx, fort in self.cleaned_df.iterrows():
            if pd.notna(fort['elevation_m']):
                # Normalize elevation for heat intensity (0-1 scale)
                max_elevation = self.cleaned_df['elevation_m'].max()
                weight = fort['elevation_m'] / max_elevation
                heat_data.append([fort['latitude'], fort['longitude'], weight])

        # Add heatmap
        HeatMap(
            heat_data,
            min_opacity=0.2,
            max_zoom=18,
            gradient={0.2: 'blue', 0.4: 'cyan', 0.6: 'lime', 0.8: 'yellow', 1.0: 'red'}
        ).add_to(m)

        # Add elevation legend
        elevation_legend = f"""
        <div style="position: fixed;
                    bottom: 50px; left: 50px; width: 200px; height: 100px;
                    background-color: white; border:2px solid grey; z-index:9999;
                    font-size:14px; padding: 10px">
        <b>Elevation Heatmap</b><br>
        <span style="color:blue">●</span> Low ({self.cleaned_df['elevation_m'].min()}m)<br>
        <span style="color:yellow">●</span> Medium<br>
        <span style="color:red">●</span> High ({self.cleaned_df['elevation_m'].max()}m)
        </div>
        """
        m.get_root().html.add_child(folium.Element(elevation_legend))

        # Save map
        map_file = os.path.join(self.output_dir, "elevation_heatmap.html")
        m.save(map_file)
        print(f"Elevation heatmap saved to {map_file}")

        return m

    def create_trek_difficulty_map(self):
        """Create trek difficulty zones map"""
        print("Creating trek difficulty zones map...")

        if self.cleaned_df is None:
            self.load_and_clean_data()

        # Center map on Maharashtra
        maharashtra_coords = [19.7515, 75.7139]
        m = folium.Map(
            location=maharashtra_coords,
            zoom_start=7,
            tiles='OpenStreetMap'
        )

        # Color mapping for trek difficulty
        difficulty_colors = {
            'Easy': 'lightgreen',
            'Medium': 'orange',
            'Hard': 'red'
        }

        # Create feature groups for each difficulty level
        difficulty_groups = {}
        for difficulty in difficulty_colors.keys():
            difficulty_groups[difficulty] = folium.FeatureGroup(name=f"{difficulty} Trek")

        # Add markers for each fort based on difficulty
        for idx, fort in self.cleaned_df.iterrows():
            difficulty = fort['trek_difficulty']
            color = difficulty_colors.get(difficulty, 'gray')

            # Popup content
            popup_content = f"""
            <div style="width: 250px;">
                <h4><b>{fort['name']}</b></h4>
                <p><b>Trek Difficulty:</b> {difficulty}</p>
                <p><b>Trek Time:</b> {fort['trek_time_hours']} hours</p>
                <p><b>Elevation:</b> {fort['elevation_m']}m</p>
                <p><b>Best Season:</b> {fort['best_season']}</p>
                <p><b>District:</b> {fort['district']}</p>
            </div>
            """

            # Create circle marker with size based on elevation
            elevation_size = max(5, min(15, fort['elevation_m'] / 100))

            folium.CircleMarker(
                location=[fort['latitude'], fort['longitude']],
                radius=elevation_size,
                popup=folium.Popup(popup_content, max_width=300),
                tooltip=f"{fort['name']} - {difficulty}",
                fillColor=color,
                color='black',
                weight=1,
                fillOpacity=0.7
            ).add_to(difficulty_groups[difficulty])

        # Add all groups to map
        for group in difficulty_groups.values():
            group.add_to(m)

        # Add layer control
        folium.LayerControl().add_to(m)

        # Add statistics for each difficulty
        difficulty_stats = self.cleaned_df['trek_difficulty'].value_counts()
        stats_html = f"""
        <div style="position: fixed;
                    bottom: 50px; left: 50px; width: 200px; height: 120px;
                    background-color: white; border:2px solid grey; z-index:9999;
                    font-size:14px; padding: 10px">
        <b>Trek Difficulty</b><br>
        <span style="color:lightgreen">●</span> Easy: {difficulty_stats.get('Easy', 0)} forts<br>
        <span style="color:orange">●</span> Medium: {difficulty_stats.get('Medium', 0)} forts<br>
        <span style="color:red">●</span> Hard: {difficulty_stats.get('Hard', 0)} forts
        </div>
        """
        m.get_root().html.add_child(folium.Element(stats_html))

        # Save map
        map_file = os.path.join(self.output_dir, "trek_difficulty_map.html")
        m.save(map_file)
        print(f"Trek difficulty map saved to {map_file}")

        return m

    def create_fort_type_distribution_map(self):
        """Create fort type distribution map with layers"""
        print("Creating fort type distribution map...")

        if self.cleaned_df is None:
            self.load_and_clean_data()

        # Center map on Maharashtra
        maharashtra_coords = [19.7515, 75.7139]
        m = folium.Map(
            location=maharashtra_coords,
            zoom_start=7,
            tiles='OpenStreetMap'
        )

        # Color mapping for fort types
        fort_type_colors = {
            'Giri Durg (Hill Fort)': 'green',
            'Jal Durg (Sea Fort)': 'blue',
            'Bhuikot (Land Fort)': 'orange',
            'Van Durg (Forest Fort)': 'darkgreen'
        }

        # Create feature groups for each fort type
        fort_groups = {}
        for fort_type in fort_type_colors.keys():
            fort_groups[fort_type] = folium.FeatureGroup(name=fort_type)

        # Add circle markers with size proportional to elevation
        for idx, fort in self.cleaned_df.iterrows():
            fort_type = fort['type']
            color = fort_type_colors.get(fort_type, 'gray')

            # Calculate marker size based on elevation (5-20 pixel radius)
            max_elevation = self.cleaned_df['elevation_m'].max()
            min_elevation = self.cleaned_df['elevation_m'].min()
            normalized_elevation = (fort['elevation_m'] - min_elevation) / (max_elevation - min_elevation)
            marker_size = 5 + (normalized_elevation * 15)

            # Popup content
            popup_content = f"""
            <div style="width: 250px;">
                <h4><b>{fort['name']}</b></h4>
                <p><b>Type:</b> {fort_type}</p>
                <p><b>Elevation:</b> {fort['elevation_m']}m</p>
                <p><b>District:</b> {fort['district']}</p>
                <p><b>Current Condition:</b> {fort['current_condition']}</p>
                <p><b>Era:</b> {fort['era']}</p>
            </div>
            """

            folium.CircleMarker(
                location=[fort['latitude'], fort['longitude']],
                radius=marker_size,
                popup=folium.Popup(popup_content, max_width=300),
                tooltip=f"{fort['name']} ({fort_type})",
                fillColor=color,
                color='white',
                weight=2,
                fillOpacity=0.8
            ).add_to(fort_groups[fort_type])

        # Add all groups to map
        for group in fort_groups.values():
            group.add_to(m)

        # Add layer control
        folium.LayerControl().add_to(m)

        # Add distribution statistics
        type_stats = self.cleaned_df['type'].value_counts()
        stats_html = f"""
        <div style="position: fixed;
                    bottom: 50px; left: 50px; width: 250px; height: 140px;
                    background-color: white; border:2px solid grey; z-index:9999;
                    font-size:12px; padding: 10px">
        <b>Fort Type Distribution</b><br>
        <span style="color:green">●</span> Hill Fort: {type_stats.get('Giri Durg (Hill Fort)', 0)}<br>
        <span style="color:blue">●</span> Sea Fort: {type_stats.get('Jal Durg (Sea Fort)', 0)}<br>
        <span style="color:orange">●</span> Land Fort: {type_stats.get('Bhuikot (Land Fort)', 0)}<br>
        <span style="color:darkgreen">●</span> Forest Fort: {type_stats.get('Van Durg (Forest Fort)', 0)}<br>
        <small>Circle size = Elevation</small>
        </div>
        """
        m.get_root().html.add_child(folium.Element(stats_html))

        # Save map
        map_file = os.path.join(self.output_dir, "fort_type_distribution_map.html")
        m.save(map_file)
        print(f"Fort type distribution map saved to {map_file}")

        return m

    def perform_spatial_analysis(self):
        """Perform spatial analysis including clustering and proximity analysis"""
        print("Performing spatial analysis...")

        if self.cleaned_df is None:
            self.load_and_clean_data()

        # Prepare coordinates for clustering
        coords = self.cleaned_df[['latitude', 'longitude']].values

        # Perform K-means clustering (optimal clusters = 6)
        n_clusters = 6
        kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        clusters = kmeans.fit_predict(coords)

        # Add cluster labels to dataframe
        self.cleaned_df['cluster'] = clusters

        # Create cluster analysis map
        maharashtra_coords = [19.7515, 75.7139]
        m = folium.Map(
            location=maharashtra_coords,
            zoom_start=7,
            tiles='OpenStreetMap'
        )

        # Color palette for clusters
        cluster_colors = ['red', 'blue', 'green', 'purple', 'orange', 'darkred']

        # Add cluster markers
        for cluster_id in range(n_clusters):
            cluster_data = self.cleaned_df[self.cleaned_df['cluster'] == cluster_id]

            for idx, fort in cluster_data.iterrows():
                folium.CircleMarker(
                    location=[fort['latitude'], fort['longitude']],
                    radius=8,
                    popup=f"<b>{fort['name']}</b><br>Cluster: {cluster_id + 1}",
                    tooltip=f"{fort['name']} (Cluster {cluster_id + 1})",
                    fillColor=cluster_colors[cluster_id],
                    color='black',
                    weight=1,
                    fillOpacity=0.8
                ).add_to(m)

        # Add cluster centroids
        for i, centroid in enumerate(kmeans.cluster_centers_):
            folium.Marker(
                location=[centroid[0], centroid[1]],
                popup=f"Cluster {i + 1} Center",
                icon=folium.Icon(color='black', icon='star')
            ).add_to(m)

        # Save cluster map
        cluster_map_file = os.path.join(self.output_dir, "cluster_analysis_map.html")
        m.save(cluster_map_file)
        print(f"Cluster analysis map saved to {cluster_map_file}")

        # Calculate distance matrix for proximity analysis
        distances = pdist(coords, metric='euclidean')
        distance_matrix = squareform(distances)

        # Convert to kilometers (rough approximation: 1 degree ≈ 111 km)
        distance_matrix_km = distance_matrix * 111

        return {
            'clusters': clusters,
            'cluster_centers': kmeans.cluster_centers_,
            'distance_matrix_km': distance_matrix_km
        }

    def create_analytics_dashboard(self):
        """Create comprehensive analytics dashboard with Plotly charts"""
        print("Creating analytics dashboard...")

        if self.cleaned_df is None:
            self.load_and_clean_data()

        # 1. District-wise Fort Distribution
        district_counts = self.cleaned_df['district'].value_counts().head(15)
        fig_districts = px.bar(
            x=district_counts.values,
            y=district_counts.index,
            orientation='h',
            title='Top 15 Districts by Number of Forts',
            labels={'x': 'Number of Forts', 'y': 'District'},
            color=district_counts.values,
            color_continuous_scale='viridis'
        )
        fig_districts.update_layout(height=600, showlegend=False)

        # 2. Fort Type Distribution Pie Chart
        type_counts = self.cleaned_df['type'].value_counts()
        fig_types = px.pie(
            values=type_counts.values,
            names=type_counts.index,
            title='Distribution of Fort Types'
        )

        # 3. Elevation Distribution Histogram
        fig_elevation = px.histogram(
            self.cleaned_df,
            x='elevation_m',
            nbins=30,
            title='Distribution of Fort Elevations',
            labels={'elevation_m': 'Elevation (meters)', 'count': 'Number of Forts'}
        )

        # 4. Trek Difficulty Distribution
        difficulty_counts = self.cleaned_df['trek_difficulty'].value_counts()
        fig_difficulty = px.bar(
            x=difficulty_counts.index,
            y=difficulty_counts.values,
            title='Trek Difficulty Distribution',
            labels={'x': 'Difficulty Level', 'y': 'Number of Forts'},
            color=difficulty_counts.values,
            color_continuous_scale='RdYlGn_r'
        )

        # 5. Elevation by Fort Type Box Plot
        fig_elevation_type = px.box(
            self.cleaned_df,
            x='type',
            y='elevation_m',
            title='Elevation Distribution by Fort Type'
        )
        fig_elevation_type.update_xaxes(tickangle=45)

        # 6. Current Condition Status
        condition_counts = self.cleaned_df['current_condition'].value_counts()
        fig_condition = px.bar(
            x=condition_counts.index,
            y=condition_counts.values,
            title='Current Condition of Forts',
            labels={'x': 'Condition', 'y': 'Number of Forts'}
        )
        fig_condition.update_xaxes(tickangle=45)

        # 7. ASI Protection Status
        asi_counts = self.cleaned_df['asi_protected'].value_counts()
        fig_asi = px.pie(
            values=asi_counts.values,
            names=['Not Protected', 'ASI Protected'],
            title='ASI Protection Status'
        )

        # 8. Best Season Distribution
        season_counts = self.cleaned_df['best_season'].value_counts()
        fig_season = px.bar(
            x=season_counts.index,
            y=season_counts.values,
            title='Best Season to Visit Forts',
            labels={'x': 'Season', 'y': 'Number of Forts'}
        )

        # Create subplot dashboard
        from plotly.subplots import make_subplots

        # Save individual charts as HTML
        charts_dir = "static/charts"
        os.makedirs(charts_dir, exist_ok=True)

        fig_districts.write_html(f"{charts_dir}/districts_distribution.html")
        fig_types.write_html(f"{charts_dir}/fort_types_pie.html")
        fig_elevation.write_html(f"{charts_dir}/elevation_histogram.html")
        fig_difficulty.write_html(f"{charts_dir}/trek_difficulty.html")
        fig_elevation_type.write_html(f"{charts_dir}/elevation_by_type.html")
        fig_condition.write_html(f"{charts_dir}/condition_status.html")
        fig_asi.write_html(f"{charts_dir}/asi_protection.html")
        fig_season.write_html(f"{charts_dir}/best_season.html")

        print("Analytics charts saved to static/charts/")

        return {
            'districts': fig_districts,
            'types': fig_types,
            'elevation': fig_elevation,
            'difficulty': fig_difficulty,
            'elevation_type': fig_elevation_type,
            'condition': fig_condition,
            'asi': fig_asi,
            'season': fig_season
        }

# Initialize and run analysis
def main():
    """Main function to run the complete analysis"""
    analyzer = MaharashtraFortsAnalyzer('maharashtra-forts.csv')

    # Load and clean data
    analyzer.load_and_clean_data()

    # Get data summary
    summary = analyzer.get_data_summary()
    print("Data Summary:")
    print(json.dumps(summary, indent=2))

    # Create all maps
    analyzer.create_main_interactive_map()
    analyzer.create_elevation_heatmap()
    analyzer.create_trek_difficulty_map()
    analyzer.create_fort_type_distribution_map()

    # Perform spatial analysis
    spatial_results = analyzer.perform_spatial_analysis()

    # Create analytics dashboard
    charts = analyzer.create_analytics_dashboard()

    print("\n✅ All analysis completed successfully!")
    print("📁 Maps saved in: static/maps/")
    print("📊 Charts saved in: static/charts/")

    return analyzer, summary, spatial_results, charts

if __name__ == "__main__":
    analyzer, summary, spatial_results, charts = main()