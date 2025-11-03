# How to Use This Template with Claude Code

## Quick Start

### Step 1: Prepare Your Files
Make sure you have `maharashtra-forts.csv` in your working directory.

### Step 2: Open Claude Code
Open your terminal and navigate to your project directory:
```bash
cd /path/to/your/project
```

### Step 3: Start Claude Code
```bash
claude-code
```

### Step 4: Copy & Paste the Prompt
Copy the entire content from either:
- `claude-code-prompt-template.md` (detailed version)
- `claude-code-quick-prompt.md` (concise version)

Paste it into Claude Code and press Enter.

### Step 5: Let It Work
Claude Code will:
1. ✅ Analyze the dataset
2. ✅ Create all visualizations
3. ✅ Build the web application
4. ✅ Deploy it online
5. ✅ Give you the live URL

**DO NOT INTERRUPT** - Let it complete the entire process.

---

## What You'll Get

### 1. Interactive Maps
- **Main Fort Map**: All 346 forts with color-coded markers
- **Elevation Heatmap**: Visualize fort heights
- **Trek Difficulty Map**: Plan your visits by difficulty
- **Type Distribution Map**: Filter by fort type

### 2. Analytics Dashboard
- District-wise statistics
- Cluster analysis
- Elevation patterns
- Historical insights
- Preservation status

### 3. Data Explorer
- Search any fort
- Filter by attributes
- Sort and download data

### 4. Live Deployment
- Professional web application
- Accessible from any device
- Shareable URL

---

## Expected Output Structure

```
your-project/
├── maharashtra-forts.csv          # Your original data
├── app.py or index.html           # Main application file
├── templates/                      # HTML pages
│   ├── index.html
│   ├── maps.html
│   ├── analytics.html
│   └── explorer.html
├── static/
│   ├── css/
│   ├── js/
│   └── maps/                       # Generated map files
├── requirements.txt                # Python dependencies
├── README.md                       # Documentation
└── deployment-info.txt             # URLs and deployment details
```

---

## If Something Goes Wrong

Claude Code is designed to handle errors autonomously, but if it stops:

1. **Check the error message** - It will likely fix it automatically
2. **Let it retry** - It should self-correct
3. **Restart if needed**: Just paste the prompt again

---

## Customization After Deployment

Once deployed, you can ask Claude Code to:
- "Add a fort comparison feature"
- "Include weather data integration"
- "Add a route planner between forts"
- "Change the color scheme to match Maharashtra flag"
- "Add photos for each fort"

Just describe what you want, and it will update the deployed application.

---

## Tips for Best Results

✅ **DO:**
- Have the CSV file ready in your directory
- Let Claude Code complete the full workflow
- Wait for the deployment URL
- Review the README it creates

❌ **DON'T:**
- Interrupt the process
- Answer questions (it shouldn't ask any)
- Manually edit files while it's working

---

## Deployment Options

Claude Code will choose the best option:

1. **GitHub Pages** (Most likely)
   - Free hosting
   - Easy to update
   - Custom domain support

2. **Vercel/Netlify** (Alternative)
   - Faster deployment
   - Built-in CI/CD
   - Serverless functions support

3. **Local Server** (Fallback)
   - Complete localhost setup
   - Port forwarding instructions
   - Docker container (optional)

---

## Example Timeline

- **Minutes 1-2**: Data analysis & exploration
- **Minutes 3-5**: Map generation
- **Minutes 6-8**: Analytics creation
- **Minutes 9-12**: Web application building
- **Minutes 13-15**: Testing & optimization
- **Minutes 16-20**: Deployment
- **Minute 21**: ✅ Live URL provided!

**Total Time**: ~20-25 minutes for complete project

---

## After Deployment

You'll receive:
1. 🌐 **Live URL** - Share with anyone
2. 📁 **Source Code** - All files organized
3. 📖 **Documentation** - How to run and modify
4. 📊 **Screenshots** - Preview of all features

---

## Support

If you need modifications after deployment, just ask Claude Code:
- "Make the markers bigger"
- "Add a dark mode"
- "Export data to Excel"
- "Add authentication"
- "Include more statistics"

It will update the live application automatically.

---

## Ready to Start?

1. Copy the prompt template
2. Open Claude Code in your project directory
3. Paste and press Enter
4. Get coffee ☕
5. Return to a deployed application! 🎉

---

**Remember**: The key instruction is **"Work autonomously, don't ask questions"** - This ensures Claude Code completes everything without interruption.

Good luck! 🚀
