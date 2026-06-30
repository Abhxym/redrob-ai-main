# 🚀 Quick Start Guide - Deploy to Hugging Face in 5 Minutes

## TL;DR - Fastest Path to Deployment

```bash
# 1. Create Space at: https://huggingface.co/new-space
#    - Choose a name
#    - Select Docker SDK
#    - Click Create

# 2. Run deployment script (Windows)
deploy.bat YOUR_USERNAME YOUR_SPACE_NAME

# OR (Linux/Mac)
chmod +x deploy.sh
./deploy.sh YOUR_USERNAME YOUR_SPACE_NAME

# 3. Wait 5-10 minutes for build
# 4. Visit: https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME
```

Done! 🎉

---

## Step-by-Step (Detailed)

### 1️⃣ Prerequisites (2 minutes)

**Install Git** (if not already installed):
- Windows: Download from [git-scm.com](https://git-scm.com)
- Mac: `brew install git`
- Linux: `sudo apt-get install git`

**Create Hugging Face Account**:
- Go to [huggingface.co/join](https://huggingface.co/join)
- Sign up (free)
- Verify email

### 2️⃣ Create Your Space (1 minute)

1. Visit [huggingface.co/new-space](https://huggingface.co/new-space)

2. Fill in details:
   ```
   Owner: [Your username]
   Space name: redrob-ai-recruiter  (or your choice)
   License: MIT
   Space SDK: Docker  ⬅️ IMPORTANT: Select Docker!
   Space hardware: CPU basic - 2 vCPU - 16GB RAM (free)
   ```

3. Click **"Create Space"**

4. Copy your Space URL:
   ```
   https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME
   ```

### 3️⃣ Deploy Project (2 minutes)

**Option A: Automated Script (Recommended)**

Open terminal in project directory:

```bash
cd c:\Projects\redrob-ai-main

# Windows:
deploy.bat YOUR_USERNAME YOUR_SPACE_NAME

# Linux/Mac:
chmod +x deploy.sh
./deploy.sh YOUR_USERNAME YOUR_SPACE_NAME
```

**Option B: Manual Steps**

```bash
# Navigate to project
cd c:\Projects\redrob-ai-main

# Switch README
copy README_HUGGINGFACE.md README.md

# Initialize git
git init
git add .
git commit -m "Deploy to Hugging Face Spaces"

# Add Hugging Face remote
git remote add space https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME

# Push
git push space main
```

### 4️⃣ Monitor Build (5-10 minutes)

1. Go to your Space URL
2. Click **"Logs"** tab
3. Watch the build progress

You'll see:
```
Building Docker image...
Installing dependencies...
Starting application...
✓ Running on http://0.0.0.0:7860
```

### 5️⃣ Test Your App (1 minute)

Once build completes:

1. Your Space URL will show the app
2. Click **"Use Default JD"** button
3. Click **"Run Pipeline"**
4. Watch real-time progress
5. View ranked results
6. Download CSV

**First run may take 30-60 seconds** (downloading ML models)

---

## Common Issues & Quick Fixes

### ❌ "SDK: Docker not found in README"

**Fix**: Ensure `README.md` has this header:
```markdown
---
sdk: docker
app_port: 7860
---
```

Use the provided `README_HUGGINGFACE.md` file.

### ❌ Build fails with "Permission denied"

**Fix**: Check Dockerfile has:
```dockerfile
USER user
RUN chown -R user:user /app
```

Already fixed in provided Dockerfile.

### ❌ "Port 7860 not responding"

**Fix**: Ensure `app.py` has:
```python
app.run(host="0.0.0.0", port=7860)
```

Already configured correctly.

### ❌ "Cannot push to repository"

**Fix 1**: Login to Hugging Face CLI:
```bash
pip install huggingface-hub
huggingface-cli login
```

**Fix 2**: Create Space first at huggingface.co/new-space

### ❌ "Out of memory during build"

**Fix**: In Space settings:
- Go to Settings → Hardware
- Upgrade to better tier (may require paid plan)

---

## Verification Checklist

After deployment, verify:

- ✅ App loads at Space URL
- ✅ "Use Default JD" button works
- ✅ Pipeline executes successfully
- ✅ Results table displays
- ✅ CSV download works
- ✅ No errors in Logs tab

---

## Next Steps

### Customize Your Space

**Update Metadata** - Edit `README.md` (was `README_HUGGINGFACE.md`):
```markdown
---
title: Your Custom Title
emoji: 🤖
colorFrom: purple
colorTo: blue
---
```

**Add Custom Domain**:
- Space Settings → Custom domain
- Add your domain (Pro tier required)

### Share Your Work

```bash
# Your Space URL
https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME

# Embed in website
<iframe src="https://YOUR-USERNAME-YOUR-SPACE-NAME.hf.space" width="100%" height="600px"></iframe>

# Direct API access
curl https://YOUR-USERNAME-YOUR-SPACE-NAME.hf.space/health
```

### Monitor Usage

- Analytics tab: View visitors, requests
- Logs tab: Monitor errors, performance
- Settings: Configure visibility, hardware

---

## Performance Tips

### Speed Up First Load

Pre-compute embeddings locally:
```bash
python preprocessing/build_candidate_profiles.py
git add data/embeddings_cache.npy
git commit -m "Add pre-computed embeddings"
git push space main
```

### Upgrade Hardware

Free tier: ~30-60s per 5K candidates
Paid tiers available for faster processing

---

## Support & Resources

- 📖 **Full Guide**: See `DEPLOYMENT_GUIDE.md`
- ✅ **Checklist**: See `PRE_DEPLOYMENT_CHECKLIST.md`
- 🐛 **Troubleshooting**: Check Space Logs tab
- 💬 **Community**: [discuss.huggingface.co](https://discuss.huggingface.co)
- 📚 **Docs**: [huggingface.co/docs/hub/spaces](https://huggingface.co/docs/hub/spaces)

---

## Example: Complete Workflow

```bash
# 1. Create Space at huggingface.co/new-space
#    Name: redrob-ai-recruiter
#    SDK: Docker

# 2. Deploy
cd c:\Projects\redrob-ai-main
deploy.bat myusername redrob-ai-recruiter

# 3. Wait for build (5-10 min)
# Watch at: https://huggingface.co/spaces/myusername/redrob-ai-recruiter

# 4. Test app
# Visit: https://huggingface.co/spaces/myusername/redrob-ai-recruiter
# - Click "Use Default JD"
# - Click "Run Pipeline"
# - Download results

# 5. Share
# Tweet: "Check out my AI recruiter at https://huggingface.co/spaces/myusername/redrob-ai-recruiter"
```

---

**You're all set! Your AI recruiter is now live on Hugging Face! 🎉**

Need help? Check `DEPLOYMENT_GUIDE.md` for detailed troubleshooting.
