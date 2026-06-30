# 📋 Step-by-Step Deployment Instructions

## Complete Deployment Workflow

Follow these steps in order for a successful deployment to Hugging Face Spaces.

---

## STEP 1: Create Hugging Face Account & Space (5 minutes)

### 1.1 Create Account
```
1. Go to: https://huggingface.co/join
2. Sign up with email or GitHub
3. Verify your email address
4. Complete profile setup
```

### 1.2 Create New Space
```
1. Visit: https://huggingface.co/new-space
2. Fill in the form:
   
   ┌─────────────────────────────────────────┐
   │ Owner: [YOUR_USERNAME]                  │
   │ Space name: redrob-ai-recruiter         │
   │ License: MIT                            │
   │ Select SDK: ⚫ Gradio                   │
   │              ⚫ Streamlit                │
   │              🔘 Docker ← SELECT THIS!   │
   │              ⚫ Static                   │
   │ Hardware: CPU basic - 2 vCPU - 16GB     │
   │ Visibility: ⚫ Public  ⚫ Private        │
   └─────────────────────────────────────────┘

3. Click "Create Space"
4. IMPORTANT: Copy your Space URL for next steps
```

**Your Space URL will be:**
```
https://huggingface.co/spaces/YOUR_USERNAME/redrob-ai-recruiter
```

---

## STEP 2: Install Prerequisites (2 minutes)

### 2.1 Check Git Installation
```bash
git --version
```

**If not installed:**
- Windows: Download from https://git-scm.com
- Mac: `brew install git`
- Linux: `sudo apt-get install git`

### 2.2 Install Hugging Face CLI (Optional but Recommended)
```bash
pip install huggingface-hub
huggingface-cli login
```

**Follow the prompts:**
```
Token: [Paste your HF token from https://huggingface.co/settings/tokens]
Add token as git credential? (Y/n): Y
```

---

## STEP 3: Prepare Project (3 minutes)

### 3.1 Navigate to Project Directory
```bash
cd c:\Projects\redrob-ai-main
```

### 3.2 Verify Project Files
```bash
# Check key files exist
dir README_HUGGINGFACE.md  # Should exist ✓
dir Dockerfile              # Should exist ✓
dir requirements.txt        # Should exist ✓
dir app.py                  # Should exist ✓
```

### 3.3 Optional: Test Locally First
```bash
# Install dependencies
pip install -r requirements.txt

# Run application
python app.py

# Open browser to http://localhost:7860
# Test with sample data
# Verify pipeline works

# Stop server: Ctrl+C
```

---

## STEP 4: Deploy to Hugging Face (5 minutes)

### Option A: Automated Deployment (RECOMMENDED)

#### Windows:
```bash
deploy.bat YOUR_USERNAME YOUR_SPACE_NAME
```

**Example:**
```bash
deploy.bat johndoe redrob-ai-recruiter
```

#### Linux/Mac:
```bash
chmod +x deploy.sh
./deploy.sh YOUR_USERNAME YOUR_SPACE_NAME
```

**Example:**
```bash
./deploy.sh johndoe redrob-ai-recruiter
```

**What the script does:**
```
✓ Backs up original README
✓ Switches to HF-optimized README
✓ Initializes git repository
✓ Stages all files
✓ Creates commit
✓ Adds HF remote
✓ Pushes to Hugging Face
```

### Option B: Manual Deployment

```bash
# Step 1: Backup and switch README
copy README.md README_ORIGINAL.md
copy README_HUGGINGFACE.md README.md

# Step 2: Initialize git (if not already)
git init

# Step 3: Stage all files
git add .

# Step 4: Create commit
git commit -m "Deploy RedRob AI Recruiter to Hugging Face Spaces"

# Step 5: Add HF Space as remote
git remote add space https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME

# Step 6: Push to HF
git push space main -f
```

---

## STEP 5: Monitor Build (10 minutes)

### 5.1 Open Space URL
```
https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME
```

### 5.2 Watch Build Logs

Click on **"Logs"** tab. You'll see:

```
Building...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[1/9] FROM docker.io/library/python:3.10-slim
[2/9] WORKDIR /app
[3/9] RUN apt-get update && apt-get install -y...
[4/9] RUN useradd -m -u 1000 user
[5/9] COPY requirements.txt .
[6/9] RUN pip install -r requirements.txt
      ↳ Installing sentence-transformers...
      ↳ Installing faiss-cpu...
      ↳ Installing flask...
[7/9] COPY --chown=user:user . .
[8/9] RUN mkdir -p /app/outputs /app/data...
[9/9] USER user

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✓ Build successful!

Starting application...
* Serving Flask app 'app'
* Running on http://0.0.0.0:7860

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✓ Application is ready!
```

### 5.3 Wait for "Running on http://0.0.0.0:7860"

⏱️ **Build time**: Usually 5-10 minutes

---

## STEP 6: Test Your Deployment (3 minutes)

### 6.1 Access Your Space

Once build completes, the Space URL will show your application.

### 6.2 Run Test Pipeline

```
┌─────────────────────────────────────────────────────┐
│  RedRob AI Recruiter                                │
├─────────────────────────────────────────────────────┤
│                                                     │
│  1. ✓ Default sample data loaded (50 candidates)   │
│                                                     │
│  2. Click "Use Default JD" button                  │
│     ↓                                               │
│  3. Click "Run Pipeline" button                    │
│     ↓                                               │
│  4. Watch progress (4 stages):                     │
│     • LOAD DATA ━━━━━━━━━━━ ✓                      │
│     • RETRIEVE  ━━━━━━━━━━━ ✓                      │
│     • RANK      ━━━━━━━━━━━ ✓                      │
│     • REASON    ━━━━━━━━━━━ ✓                      │
│     • SAVE CSV  ━━━━━━━━━━━ ✓                      │
│     ↓                                               │
│  5. View results table with 100 ranked candidates  │
│     ↓                                               │
│  6. Click "Download CSV" to get submission.csv     │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### 6.3 Verify Health Endpoint

```bash
curl https://YOUR-USERNAME-YOUR-SPACE-NAME.hf.space/health
```

**Expected response:**
```json
{
  "status": "healthy",
  "service": "RedRob AI Recruiter",
  "version": "1.0.0"
}
```

---

## STEP 7: Share Your Work (2 minutes)

### 7.1 Get Your Links

```
Space URL (Public):
https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME

Direct App URL:
https://YOUR-USERNAME-YOUR-SPACE-NAME.hf.space

Embed Code:
<iframe src="https://YOUR-USERNAME-YOUR-SPACE-NAME.hf.space" 
        width="100%" height="600px"></iframe>
```

### 7.2 Share on Social Media

**Twitter/X:**
```
🚀 Just deployed my AI-powered recruiter on @huggingface Spaces!

✅ Semantic candidate search
✅ Multi-signal ranking
✅ Real-time processing
✅ Free & open source

Try it: https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME

#MachineLearning #AIRecruiter #HuggingFace
```

**LinkedIn:**
```
Excited to share my latest project: RedRob AI Recruiter! 🤖

An end-to-end ML pipeline that intelligently ranks candidates using:
• FAISS semantic search
• Multi-signal composite scoring
• Automated reasoning generation

Built with Python, Flask, and sentence-transformers.
Deployed on Hugging Face Spaces.

Try it here: [Your Space URL]

#AI #MachineLearning #Python #OpenSource
```

---

## STEP 8: Optimize & Monitor (Ongoing)

### 8.1 Monitor Usage

Visit Space Analytics:
```
https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME/analytics
```

Check:
- ✓ Number of visitors
- ✓ API requests
- ✓ Popular features
- ✓ Error rates

### 8.2 Check Logs Regularly

```
Space → Logs tab
```

Look for:
- ⚠️ Warnings
- ❌ Errors
- ⏱️ Slow operations
- 💾 Memory usage

### 8.3 Optimize Performance (Optional)

**Pre-compute embeddings:**
```bash
# Run locally
python preprocessing/build_candidate_profiles.py

# Commit cache files
git add data/embeddings_cache.npy data/candidate_ids_cache.json
git commit -m "Add pre-computed embeddings for faster loading"
git push space main
```

**Upgrade hardware:**
```
Space → Settings → Hardware
Select: CPU Upgrade or GPU option
(Requires paid plan)
```

---

## Troubleshooting Guide

### Problem: Build fails with "SDK not found"

**Solution:**
```bash
# Ensure README.md has this header:
---
sdk: docker
app_port: 7860
---
```

Use the provided `README_HUGGINGFACE.md`.

### Problem: "Cannot push to repository"

**Solution 1 - Login to HF:**
```bash
huggingface-cli login
```

**Solution 2 - Check Space exists:**
- Verify you created the Space at huggingface.co
- Check URL is correct

**Solution 3 - Check permissions:**
- Ensure you're the Space owner
- Verify account has push access

### Problem: Application error after build

**Solution:**
```
1. Check Logs tab for Python errors
2. Verify port 7860 is configured
3. Test locally first: python app.py
4. Check all dependencies in requirements.txt
```

### Problem: Slow performance

**Solution:**
```
1. First run is always slower (model download)
2. Pre-compute embeddings (see optimization)
3. Upgrade hardware tier
4. Check logs for bottlenecks
```

### Problem: Out of memory during build

**Solution:**
```
Space → Settings → Hardware
Upgrade to: CPU Upgrade or higher tier
```

---

## Success Criteria ✓

Your deployment is successful when:

- ✅ Build completes without errors
- ✅ App loads at Space URL
- ✅ Health endpoint returns 200 OK
- ✅ Default JD loads correctly
- ✅ Pipeline executes successfully
- ✅ Results display in table
- ✅ CSV download works
- ✅ No errors in Logs tab

---

## What's Next?

### Immediate
- ✅ Test all features thoroughly
- ✅ Share with friends/colleagues
- ✅ Submit to hackathon (if applicable)
- ✅ Add to portfolio

### Short Term
- Gather user feedback
- Monitor analytics
- Fix any bugs
- Optimize performance

### Long Term
- Add new features
- Improve UI/UX
- Scale to larger datasets
- Integrate real APIs

---

## Support Resources

### Documentation
- `QUICK_START.md` - Fast 5-minute guide
- `DEPLOYMENT_GUIDE.md` - Detailed instructions
- `PRE_DEPLOYMENT_CHECKLIST.md` - Verification list
- `DEPLOYMENT_SUMMARY.md` - Overview & status

### External Resources
- [HF Spaces Docs](https://huggingface.co/docs/hub/spaces)
- [HF Docker SDK](https://huggingface.co/docs/hub/spaces-sdks-docker)
- [HF Community](https://discuss.huggingface.co)

### Get Help
1. Check Space Logs tab
2. Review troubleshooting section above
3. Ask in HF Community forum
4. Check project GitHub issues

---

## Congratulations! 🎉

You've successfully deployed RedRob AI Recruiter to Hugging Face Spaces!

**Your live application:** https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME

---

**Last Updated**: 2024  
**Target Platform**: Hugging Face Spaces  
**Deployment Status**: ✅ READY
