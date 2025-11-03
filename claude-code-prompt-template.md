# Claude Code Prompt Template: Maharashtra Forts Geographic Analysis & Deployment

## INSTRUCTIONS FOR CLAUDE CODE

You are working on a Maharashtra Heritage Forts geographic analysis and visualization project. Work autonomously and make all decisions yourself. Do NOT ask me any questions - proceed with best practices and reasonable assumptions.

---

## PROJECT REQUIREMENTS

### 1. DATA HANDLING
- Read the CSV file `maharashtra-forts.csv` from the current working directory
- Clean and prepare data for analysis
- Handle any missing values appropriately

### 2. GEOGRAPHIC ANALYSIS & INTERACTIVE MAPPING

Create a comprehensive web application with the following visualizations:

#### A. Main Interactive Map (Folium)
- Plot all 346 forts on Maharashtra map
- Color-code markers by fort type:
  - **Giri Durg (Hill Fort)**: Green
  - **Jal Durg (Sea Fort)**: Blue
  - **Bhuikot (Land Fort)**: Orange
  - **Van Durg (Forest Fort)**: Dark Green
- Add custom popups showing:
  - Fort name
  - Type
  - District
  - Elevation
  - Trek difficulty
  - Best season to visit
  - Key historical events
- Add layer controls to toggle fort types on/off
- Include marker clusters for better performance
- Center map on Maharashtra coordinates (19.7515, 75.7139)

#### B. Elevation Heatmap
- Create a heat map showing fort elevations
- Use color gradient from low (blue) to high (red) elevation
- Add legend showing elevation ranges

#### C. Trek Difficulty Zones Map
- Color-code forts by trek difficulty (Easy/Medium/Hard)
- Use distinct colors:
  - Easy: Light Green
  - Medium: Yellow/Orange
  - Hard: Red
- Add statistics for each difficulty level

#### D. Fort Type Distribution Map
- Create separate layers for each fort type
- Add circle markers with size proportional to elevation
- Include toggle controls

### 3. SPATIAL ANALYSIS VISUALIZATIONS

Create the following charts and analyses:

#### A. District-wise Fort Distribution
- Bar chart showing number of forts per district
- Sort by count (descending)
- Include percentages

#### B. Cluster Analysis
- Perform K-means clustering on fort coordinates
- Visualize clusters on a map
- Identify geographic concentration zones
- Create 5-7 optimal clusters

#### C. Proximity Analysis
- Calculate distance matrix between forts
- Find nearest neighbors for each fort
- Visualize fort pairs within 20km, 50km, and 100km
- Create network graph showing connected forts

#### D. Elevation Distribution
- Histogram of fort elevations
- Box plot by fort type
- Violin plot showing distribution patterns
- Statistical summary (mean, median, quartiles)

### 4. ADDITIONAL ANALYTICS

Include these insights:

- **Fort Type Analysis**: Pie chart showing proportion of each type
- **Condition Status**: Bar chart of current condition distribution
- **Era Distribution**: Timeline visualization of construction periods
- **Trek Difficulty Distribution**: Count and percentage by difficulty
- **ASI Protection Status**: Compare protected vs non-protected forts
- **Seasonal Recommendations**: Best season analysis with counts
- **Top Districts**: Top 10 districts by fort count
- **Elevation Statistics**: By fort type and district

### 5. WEB APPLICATION STRUCTURE

Create a multi-page web application with:

#### Homepage (index.html)
- Project overview
- Quick statistics dashboard
- Navigation to other pages

#### Interactive Maps Page (maps.html)
- All 4 interactive maps (main, elevation, difficulty, type distribution)
- Embedded Folium maps
- Responsive design

#### Analytics Dashboard (analytics.html)
- All charts and visualizations
- Statistical summaries
- Interactive Plotly charts

#### Data Explorer (explorer.html)
- Searchable/filterable data table
- Download options
- Sort and filter capabilities

### 6. TECHNICAL REQUIREMENTS

#### Python Libraries to Use:
```python
pandas
folium
plotly
scikit-learn
numpy
matplotlib
seaborn
scipy
branca
```

#### Web Framework:
- Use Flask or create static HTML files
- Include Bootstrap CSS for responsive design
- Add custom CSS for styling

#### File Structure:
```
project/
├── maharashtra-forts.csv
├── app.py (if using Flask)
├── templates/
│   ├── index.html
│   ├── maps.html
│   ├── analytics.html
│   └── explorer.html
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── maps/
│       └── (generated map HTML files)
└── README.md
```

### 7. DEPLOYMENT

Deploy the application using one of these options (choose the most appropriate):

#### Option A: GitHub Pages (Recommended for static site)
- Create GitHub repository
- Generate static HTML files
- Deploy to GitHub Pages
- Provide the live URL

#### Option B: Vercel/Netlify
- Deploy using Vercel or Netlify
- Configure deployment settings
- Provide the live URL

#### Option C: Local Server Documentation
- If deployment not feasible, create detailed instructions
- Include localhost setup guide
- Package everything for easy local running

### 8. DELIVERABLES

Provide:
1. ✅ All source code files
2. ✅ Generated map HTML files
3. ✅ Analytics visualizations (as HTML or PNG)
4. ✅ Comprehensive README.md with:
   - Project description
   - How to run locally
   - Deployment URL (if applicable)
   - Features list
   - Technologies used
   - Screenshots/previews
5. ✅ requirements.txt with all dependencies
6. ✅ Clear folder structure

### 9. QUALITY STANDARDS

- Write clean, well-commented code
- Use professional visualization aesthetics
- Ensure mobile responsiveness
- Optimize performance for 346 data points
- Add error handling
- Include loading indicators where appropriate
- Use semantic HTML
- Follow PEP 8 for Python code

### 10. EXECUTION GUIDELINES

**IMPORTANT AUTONOMOUS OPERATION RULES:**

- ✅ Make ALL decisions yourself
- ✅ Use best practices and common conventions
- ✅ Choose reasonable default values
- ✅ Proceed with the most logical approach
- ✅ Complete the entire project end-to-end
- ✅ Fix any errors you encounter
- ✅ Optimize and refine without asking
- ❌ DO NOT ask me questions
- ❌ DO NOT wait for my input
- ❌ DO NOT ask for clarification
- ❌ DO NOT request permission to proceed

If you encounter ambiguity:
- Choose the most professional/standard approach
- Use industry best practices
- Prioritize user experience and visual appeal
- Make it work first, then optimize

---

## EXAMPLE EXECUTION FLOW

1. Read and explore the CSV file
2. Create data analysis scripts
3. Generate all maps and visualizations
4. Build web application structure
5. Create HTML pages with embedded visualizations
6. Style with CSS
7. Test all functionality
8. Deploy to chosen platform
9. Provide complete documentation and URLs

---

## SUCCESS CRITERIA

The project is complete when:
- ✅ All 4 map types are created and interactive
- ✅ All spatial analyses are visualized
- ✅ Web application is functional and responsive
- ✅ Application is deployed and accessible via URL
- ✅ All code is documented and organized
- ✅ README provides clear instructions

---

## START NOW

Begin working on this project immediately. Work through each section systematically. Deploy the final solution and provide me with the live URL and complete codebase.

GO!
