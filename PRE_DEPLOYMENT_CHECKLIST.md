# 📋 Pre-Deployment Checklist

Complete this checklist before deploying to Hugging Face Spaces.

## ✅ Prerequisites

- [ ] **Hugging Face Account Created**
  - Sign up at [huggingface.co](https://huggingface.co)
  - Verify your email address

- [ ] **Git Installed**
  - Check: Run `git --version` in terminal
  - Install from: [git-scm.com](https://git-scm.com)

- [ ] **Hugging Face CLI Installed** (Optional but recommended)
  ```bash
  pip install huggingface-hub
  huggingface-cli login
  ```

## ✅ Project Preparation

- [ ] **All Files Present**
  - [x] `app.py` - Flask application
  - [x] `main.py` - CLI entry point
  - [x] `requirements.txt` - Python dependencies
  - [x] `Dockerfile` - Container configuration
  - [x] `README_HUGGINGFACE.md` - HF Space documentation
  - [x] `.dockerignore` - Build exclusions
  - [x] `.gitignore` - Git exclusions
  - [x] `templates/index.html` - Web interface
  - [x] `retrieval/`, `ranking/`, `reasoning/`, `outputs/` - Core modules

- [ ] **Test Locally First**
  ```bash
  # Install dependencies
  pip install -r requirements.txt
  
  # Run locally
  python app.py
  
  # Visit http://localhost:7860
  # Test with sample data
  # Verify pipeline works end-to-end
  ```

- [ ] **Docker Build Test** (Recommended)
  ```bash
  # Build Docker image
  docker build -t redrob-ai-test .
  
  # Run container
  docker run -p 7860:7860 redrob-ai-test
  
  # Test at http://localhost:7860
  ```

## ✅ Configuration

- [ ] **Update `submission_metadata.yaml`** (if needed)
  ```yaml
  team_name: "your-team-name"
  github_repo: "https://github.com/YOUR_USERNAME/redrob-ai-main"
  sandbox_link: "https://huggingface.co/spaces/YOUR_USERNAME/redrob-ranker"
  ```

- [ ] **Review `requirements.txt`**
  - All dependencies listed
  - Versions compatible
  - No security vulnerabilities

- [ ] **Review `Dockerfile`**
  - Port 7860 exposed
  - User permissions correct
  - Health check configured

## ✅ Hugging Face Space Setup

- [ ] **Create Space**
  1. Go to [huggingface.co/new-space](https://huggingface.co/new-space)
  2. Choose Space name (e.g., `redrob-ai-recruiter`)
  3. Select **Docker** as SDK
  4. Choose visibility (Public/Private)
  5. Click "Create Space"

- [ ] **Note Your Space Details**
  - Username: `__________________`
  - Space Name: `__________________`
  - Space URL: `https://huggingface.co/spaces/________/________`

## ✅ Security & Privacy

- [ ] **No Secrets in Code**
  - No API keys hardcoded
  - No passwords in files
  - No sensitive data committed

- [ ] **Review `.gitignore`**
  - Excludes `__pycache__/`
  - Excludes `.env` files
  - Excludes local config

- [ ] **Data Privacy**
  - Sample data is anonymized
  - No real candidate PII in repo
  - Dataset upload is secure

## ✅ Documentation

- [ ] **README_HUGGINGFACE.md Complete**
  - Clear description
  - Usage instructions
  - Example workflows
  - Technical details

- [ ] **DEPLOYMENT_GUIDE.md Reviewed**
  - Understand each step
  - Troubleshooting section clear

## ✅ Performance Optimization

- [ ] **Pre-compute Embeddings** (Optional)
  ```bash
  python preprocessing/build_candidate_profiles.py
  ```
  - Creates `data/embeddings_cache.npy`
  - Faster first run on HF Spaces
  - Add to git: `git add data/embeddings_cache.npy`

- [ ] **Reduce Docker Image Size**
  - `.dockerignore` configured
  - Unnecessary files excluded
  - Multi-stage build (if needed)

## ✅ Testing Strategy

- [ ] **Local Tests Pass**
  - Flask app runs without errors
  - Sample data loads correctly
  - Pipeline completes successfully
  - CSV output validates

- [ ] **Browser Compatibility**
  - Chrome/Edge ✓
  - Firefox ✓
  - Safari ✓
  - Mobile responsive ✓

- [ ] **Error Handling**
  - Upload failures handled gracefully
  - Invalid data shows clear errors
  - Pipeline errors logged properly

## ✅ Deployment Ready

- [ ] **Git Repository Clean**
  ```bash
  git status  # Check for uncommitted changes
  git log     # Review commit history
  ```

- [ ] **Remote URL Set**
  ```bash
  # Will be set by deploy script
  git remote -v
  ```

- [ ] **Deployment Script Ready**
  - Windows: `deploy.bat YOUR_USERNAME SPACE_NAME`
  - Linux/Mac: `./deploy.sh YOUR_USERNAME SPACE_NAME`

## 🚀 Ready to Deploy!

Once all boxes are checked:

### Option 1: Automated Deployment

**Windows:**
```bash
deploy.bat YOUR_USERNAME SPACE_NAME
```

**Linux/Mac:**
```bash
chmod +x deploy.sh
./deploy.sh YOUR_USERNAME SPACE_NAME
```

### Option 2: Manual Deployment

```bash
# 1. Backup and switch README
cp README.md README_ORIGINAL.md
cp README_HUGGINGFACE.md README.md

# 2. Initialize git
git init
git add .
git commit -m "Initial deployment to Hugging Face Spaces"

# 3. Add remote
git remote add space https://huggingface.co/spaces/YOUR_USERNAME/SPACE_NAME

# 4. Push
git push space main
```

## 📊 Post-Deployment

After deployment completes:

- [ ] **Visit Space URL**
  - `https://huggingface.co/spaces/YOUR_USERNAME/SPACE_NAME`

- [ ] **Monitor Build Logs**
  - Click "Logs" tab in Space
  - Watch Docker build progress (~5-10 min)

- [ ] **Test Live Application**
  - Load sample data
  - Run pipeline
  - Download results
  - Validate output

- [ ] **Check Health Endpoint**
  - Visit: `https://huggingface.co/spaces/YOUR_USERNAME/SPACE_NAME/health`
  - Should return: `{"status": "healthy", ...}`

- [ ] **Performance Monitoring**
  - First load time
  - Pipeline execution time
  - Memory usage (in Space logs)

- [ ] **Share Your Space**
  - Tweet/LinkedIn post
  - Add to portfolio
  - Submit to hackathon

## 🐛 If Something Goes Wrong

### Build Fails
- Check Logs tab for error messages
- Verify Dockerfile syntax
- Check all dependencies in requirements.txt

### App Doesn't Start
- Verify port 7860 in app.py
- Check app.py runs locally
- Review container logs

### Performance Issues
- Consider upgrading hardware tier
- Check if embeddings are cached
- Monitor memory usage in logs

### Can't Push to Space
- Run: `huggingface-cli login`
- Check Space exists and is accessible
- Verify git remote URL is correct

## 📞 Support

- **HF Docs**: [huggingface.co/docs/hub/spaces](https://huggingface.co/docs/hub/spaces)
- **Community**: [discuss.huggingface.co](https://discuss.huggingface.co)
- **GitHub Issues**: Create issue in your repo

---

**Good luck with your deployment! 🚀**
