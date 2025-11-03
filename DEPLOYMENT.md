# 🚀 Deployment Guide - Maharashtra Heritage Forts

This guide provides step-by-step instructions for deploying the Maharashtra Heritage Forts application using different platforms.

## 📋 Prerequisites

- Git installed on your local machine
- GitHub account
- Python 3.9+ (for local development)
- Modern web browser

## 🎯 Deployment Options

### 1. GitHub Pages (Recommended) ⭐

GitHub Pages provides free static site hosting with automatic SSL and custom domain support.

#### Step 1: Fork or Clone Repository
```bash
# Option A: Clone directly
git clone https://github.com/your-username/shivaji-forts.git
cd shivaji-forts

# Option B: Fork on GitHub, then clone your fork
git clone https://github.com/YOUR_USERNAME/shivaji-forts.git
cd shivaji-forts
```

#### Step 2: Generate Static Site
```bash
# Install dependencies
pip install -r requirements.txt

# Generate static site
python create_static_site.py
```

#### Step 3: Commit and Push
```bash
git add docs/
git commit -m "Add static site for GitHub Pages deployment"
git push origin main
```

#### Step 4: Enable GitHub Pages
1. Go to your repository on GitHub
2. Click **Settings** tab
3. Scroll to **Pages** section
4. Under **Source**, select **Deploy from a branch**
5. Choose **main** branch and **/ (root)** folder
6. Wait 5-10 minutes for deployment

#### Step 5: Access Your Site
Your site will be available at: `https://YOUR_USERNAME.github.io/shivaji-forts/`

---

### 2. Vercel Deployment 🔗

Vercel offers excellent performance with global CDN and automatic deployments.

#### Step 1: Prepare for Vercel
Create `vercel.json` configuration:
```json
{
  "version": 2,
  "builds": [
    {
      "src": "create_static_site.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/static/(.*)",
      "dest": "/docs/static/$1"
    },
    {
      "src": "/(.*)",
      "dest": "/docs/$1"
    }
  ]
}
```

#### Step 2: Deploy to Vercel
1. Visit [vercel.com](https://vercel.com)
2. Sign up/Login with GitHub
3. Click **"New Project"**
4. Import your GitHub repository
5. Configure:
   - **Build Command**: `pip install -r requirements.txt && python create_static_site.py`
   - **Output Directory**: `docs`
6. Click **Deploy**

#### Step 3: Access Your Site
Vercel will provide a URL like: `https://your-project-name.vercel.app`

---

### 3. Netlify Deployment 🌐

Netlify provides continuous deployment with form handling and serverless functions.

#### Step 1: Create Netlify Configuration
Create `netlify.toml`:
```toml
[build]
  command = "pip install -r requirements.txt && python create_static_site.py"
  publish = "docs"

[build.environment]
  PYTHON_VERSION = "3.9"

[[redirects]]
  from = "/*"
  to = "/index.html"
  status = 200
```

#### Step 2: Deploy to Netlify
1. Visit [netlify.com](https://netlify.com)
2. Sign up/Login with GitHub
3. Click **"New site from Git"**
4. Choose your repository
5. Configure:
   - **Build command**: `pip install -r requirements.txt && python create_static_site.py`
   - **Publish directory**: `docs`
6. Click **Deploy site**

#### Step 3: Access Your Site
Netlify will provide a URL like: `https://random-name-123456.netlify.app`

---

### 4. Local Flask Development 💻

For development and testing purposes.

#### Step 1: Setup Environment
```bash
# Clone repository
git clone https://github.com/your-username/shivaji-forts.git
cd shivaji-forts

# Install dependencies
pip install -r requirements.txt
```

#### Step 2: Run Flask Application
```bash
python app.py
```

#### Step 3: Access Application
Open browser and go to: `http://localhost:8080`

---

### 5. Docker Deployment 🐳

For containerized deployment across different environments.

#### Step 1: Create Dockerfile
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

RUN python data_analysis.py
RUN python create_static_site.py

EXPOSE 8080

CMD ["python", "app.py"]
```

#### Step 2: Build and Run
```bash
# Build Docker image
docker build -t maharashtra-forts .

# Run container
docker run -p 8080:8080 maharashtra-forts
```

#### Step 3: Access Application
Visit: `http://localhost:8080`

---

## 🔧 Environment Configuration

### Environment Variables
For production deployments, you may want to set:

```bash
# Flask configuration
export FLASK_ENV=production
export FLASK_DEBUG=False

# Application configuration
export PORT=8080
export HOST=0.0.0.0
```

### Production Considerations

#### Security Headers
Add security headers for production:
```python
# In app.py
@app.after_request
def after_request(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    return response
```

#### Performance Optimization
1. **Enable Gzip Compression**
2. **Set Cache Headers**
3. **Optimize Images**
4. **Minify CSS/JS**

---

## 🌍 Custom Domain Setup

### GitHub Pages Custom Domain
1. Add `CNAME` file to `docs/` directory:
   ```
   your-domain.com
   ```
2. Configure DNS:
   ```
   Type: CNAME
   Name: www
   Value: your-username.github.io
   ```

### Vercel Custom Domain
1. Go to Vercel Dashboard
2. Select your project
3. Go to **Settings** → **Domains**
4. Add your domain
5. Configure DNS as instructed

### Netlify Custom Domain
1. Go to Netlify Dashboard
2. Select your site
3. Go to **Site settings** → **Domain management**
4. Add custom domain
5. Update DNS records

---

## 🔍 Troubleshooting

### Common Issues

#### 1. GitHub Pages Not Loading
- **Check GitHub Pages settings**
- **Verify `docs/` folder exists**
- **Ensure `.nojekyll` file is present**
- **Wait 5-10 minutes for propagation**

#### 2. Maps Not Displaying
- **Check if map files exist in `static/maps/`**
- **Verify iframe sources are correct**
- **Check browser console for errors**

#### 3. Charts Not Loading
- **Ensure chart files exist in `static/charts/`**
- **Check Plotly.js CDN availability**
- **Verify JavaScript execution**

#### 4. Data Not Loading in Explorer
- **Check if `forts_data.json` exists**
- **Verify JSON format is valid**
- **Check network requests in browser**

### Debug Steps

1. **Check Browser Console**
   ```javascript
   // Open browser dev tools (F12)
   // Look for JavaScript errors
   console.log("Debug information");
   ```

2. **Verify File Paths**
   ```bash
   # Check if all files exist
   ls -la docs/static/maps/
   ls -la docs/static/charts/
   ls -la docs/static/forts_data.json
   ```

3. **Test Locally First**
   ```bash
   # Test Flask app locally
   python app.py

   # Test static site locally
   cd docs
   python -m http.server 8000
   ```

---

## 📊 Performance Monitoring

### Key Metrics to Monitor
- **Page Load Time**: < 3 seconds
- **Map Rendering**: < 5 seconds
- **Chart Loading**: < 2 seconds
- **Mobile Performance**: Lighthouse score > 90

### Monitoring Tools
- **Google PageSpeed Insights**
- **GTmetrix**
- **Lighthouse (built into Chrome)**
- **Pingdom**

### Optimization Tips
1. **Optimize Images**: Compress and use appropriate formats
2. **Minimize HTTP Requests**: Combine CSS/JS files
3. **Enable Caching**: Set appropriate cache headers
4. **Use CDN**: Leverage content delivery networks

---

## 🔄 Continuous Deployment

### GitHub Actions (Recommended)
Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to GitHub Pages

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v2

    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.9

    - name: Install dependencies
      run: |
        pip install -r requirements.txt

    - name: Generate static site
      run: |
        python create_static_site.py

    - name: Deploy to GitHub Pages
      uses: peaceiris/actions-gh-pages@v3
      with:
        github_token: ${{ secrets.GITHUB_TOKEN }}
        publish_dir: ./docs
```

### Automatic Updates
- **Data Updates**: Automate CSV updates from external sources
- **Map Regeneration**: Automatic map updates when data changes
- **Performance Testing**: Automated performance monitoring

---

## 📈 Scaling Considerations

### High Traffic Scenarios
1. **CDN Integration**: CloudFlare, AWS CloudFront
2. **Load Balancing**: Multiple server instances
3. **Database Optimization**: If migrating from CSV to database
4. **Caching Strategy**: Redis/Memcached for dynamic content

### Multi-region Deployment
- **Geographic Distribution**: Deploy to multiple regions
- **Edge Computing**: Use edge functions for dynamic content
- **Content Localization**: Region-specific content and languages

---

## 🔒 Security Best Practices

### Production Security
1. **HTTPS Only**: Force SSL/TLS encryption
2. **Security Headers**: Implement proper headers
3. **Input Validation**: Sanitize all user inputs
4. **Rate Limiting**: Prevent abuse and DDoS
5. **Regular Updates**: Keep dependencies updated

### Data Protection
- **No Sensitive Data**: Ensure no sensitive information in public repo
- **API Keys**: Use environment variables for any API keys
- **User Privacy**: Implement privacy policies if collecting user data

---

## 📞 Support & Maintenance

### Regular Maintenance Tasks
- **Dependency Updates**: Monthly security updates
- **Data Verification**: Quarterly data accuracy checks
- **Performance Monitoring**: Weekly performance reviews
- **Backup Strategy**: Regular data backups

### Getting Help
- **GitHub Issues**: For bug reports and feature requests
- **Documentation**: Check README and inline comments
- **Community**: Engage with contributors and users

---

**🚀 Your Maharashtra Heritage Forts application is now ready for deployment!**

Choose the deployment method that best fits your needs and follow the corresponding steps above. For any questions or issues, please refer to the troubleshooting section or create an issue on GitHub.

---

*Happy Deploying! 🏰*