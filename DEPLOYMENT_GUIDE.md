# 🚀 Hugging Face Spaces Deployment Guide

## Prerequisites

1. **Hugging Face Account**: Sign up at [huggingface.co](https://huggingface.co)
2. **Git**: Installed on your system
3. **Git LFS**: Install from [git-lfs.github.com](https://git-lfs.github.com)

## Step-by-Step Deployment

### 1. Create a New Space

1. Go to [huggingface.co/spaces](https://huggingface.co/spaces)
2. Click **"Create new Space"**
3. Configure your Space:
   - **Space name**: `redrob-ai-recruiter` (or your preferred name)
   - **License**: MIT
   - **Select the Space SDK**: **Docker**
   - **Space hardware**: CPU basic (free tier) or upgrade for better performance
   - **Visibility**: Public or Private

4. Click **"Create Space"**

### 2. Prepare Your Local Repository

```bash
# Navigate to your project directory
cd c:\Projects\redrob-ai-main

# Initialize git if not already done
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: RedRob AI Recruiter"
```

### 3. Connect to Hugging Face Space

```bash
# Add Hugging Face Space as remote (replace YOUR_USERNAME and SPACE_NAME)
git remote add space https://huggingface.co/spaces/YOUR_USERNAME/SPACE_NAME

# Example:
# git remote add space https://huggingface.co/spaces/johndoe/redrob-ai-recruiter
```

### 4. Rename README for Hugging Face

```bash
# Backup original README
copy README.md README_ORIGINAL.md

# Use the Hugging Face optimized README
copy README_HUGGINGFACE.md README.md

# Add and commit
git add README.md README_ORIGINAL.md
git commit -m "Update README for Hugging Face deployment"
```

### 5. Push to Hugging Face

```bash
# Push to Hugging Face Space
git push space main

# If you're on 'master' branch instead of 'main':
# git push space master:main
```

### 6. Monitor Deployment

1. Go to your Space URL: `https://huggingface.co/spaces/YOUR_USERNAME/SPACE_NAME`
2. Click on **"Logs"** tab to monitor the build process
3. Docker build typically takes 5-10 minutes
4. Once complete, your app will be live at the Space URL

## Environment Configuration (Optional)

If you need to set environment variables:

1. Go to your Space settings
2. Navigate to **"Repository secrets"**
3. Add variables like:
   - `PORT=7860` (already set in Dockerfile)
   - Any API keys if needed

## Troubleshooting

### Build Fails - Out of Memory

**Solution**: Upgrade to a better hardware tier:
- Go to Space Settings → Hardware
- Select CPU Upgrade or GPU option

### Port Issues

**Error**: Application not responding

**Solution**: Ensure `PORT=7860` is set and Flask binds to `0.0.0.0`:
```python
app.run(host="0.0.0.0", port=7860)
```

### Permissions Errors

**Error**: Cannot write to directory

**Solution**: Check Dockerfile permissions:
```dockerfile
RUN chown -R user:user /app
USER user
```

### Missing Files After Deploy

**Error**: Files not found in container

**Solution**: Check `.dockerignore` - ensure critical files aren't excluded

### Slow First Load

**Reason**: Downloading transformer models (~80MB)

**Solution**: Normal behavior. Subsequent loads will be faster (cached).

## Performance Optimization

### 1. Persistent Storage (Pro Tier)

Upgrade to Pro for persistent disk storage to cache:
- Embeddings
- Model weights
- Processed data

### 2. Upgrade Hardware

For better performance:
- **CPU Basic** (Free): ~30-60s per 5K candidates
- **CPU Upgrade**: ~15-30s per 5K candidates  
- **Small GPU**: ~5-10s per 5K candidates

### 3. Pre-compute Embeddings

Include pre-computed embeddings in deployment:
```bash
# Run locally first
python preprocessing/build_candidate_profiles.py

# Commit the cache files
git add data/embeddings_cache.npy data/candidate_ids_cache.json
git commit -m "Add pre-computed embeddings"
git push space main
```

## Custom Domain (Optional)

1. Go to Space Settings
2. Under **"Custom domain"**
3. Add your domain and configure DNS

## Updating Your Space

```bash
# Make changes to your code
git add .
git commit -m "Your update message"
git push space main

# Space will automatically rebuild and redeploy
```

## Monitoring

### Check Logs
```bash
# View real-time logs
huggingface-cli space logs YOUR_USERNAME/SPACE_NAME --follow
```

### View Usage Stats
- Go to Space → Analytics tab
- See visitor count, API calls, etc.

## Cleanup

### Delete Space
1. Go to Space Settings
2. Scroll to bottom
3. Click **"Delete this Space"**

## Cost Considerations

- **Free Tier**: Perfect for demos and light usage
- **Pro Tier** ($9/month): Better performance + persistent storage
- **Enterprise**: Contact HF for custom solutions

## Support Resources

- [Hugging Face Spaces Documentation](https://huggingface.co/docs/hub/spaces)
- [Docker Spaces Guide](https://huggingface.co/docs/hub/spaces-sdks-docker)
- [Community Forums](https://discuss.huggingface.co/)

## Security Best Practices

1. **Never commit secrets**: Use environment variables
2. **Validate uploads**: Check file types and sizes
3. **Rate limiting**: Consider adding for production use
4. **HTTPS**: Automatically provided by Hugging Face

## Example: Complete Deployment Script

```bash
#!/bin/bash

# Configuration
HF_USERNAME="YOUR_USERNAME"
SPACE_NAME="redrob-ai-recruiter"

# Navigate to project
cd c:\Projects\redrob-ai-main

# Initialize git
git init
git add .
git commit -m "Initial commit"

# Setup README for HF
cp README.md README_ORIGINAL.md
cp README_HUGGINGFACE.md README.md
git add README.md
git commit -m "Update README for HF"

# Add remote and push
git remote add space https://huggingface.co/spaces/${HF_USERNAME}/${SPACE_NAME}
git push space main

echo "Deployment initiated! Check: https://huggingface.co/spaces/${HF_USERNAME}/${SPACE_NAME}"
```

---

**Your Space is now live! 🎉**

Access it at: `https://huggingface.co/spaces/YOUR_USERNAME/SPACE_NAME`
