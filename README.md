# RedRob AI Recruiter 🤖

**Intelligent Candidate Discovery & Ranking System** - Built for the India Runs Data & AI Challenge

An end-to-end ML pipeline that intelligently ranks candidates against job descriptions using multi-signal composite scoring with semantic retrieval.

---

## 🛠️ Tech Stack

### Frontend
- **[Streamlit](https://streamlit.io/)** `1.28.0+` - Interactive web application framework
  - Real-time UI updates
  - Built-in widgets and components
  - Session state management
  - File upload handling

### Machine Learning & AI
- **[sentence-transformers](https://www.sbert.net/)** `2.2.0+` - Semantic text embeddings
  - Model: `all-MiniLM-L6-v2` (80MB, optimized for speed)
  - 384-dimensional embeddings
  - Cosine similarity for semantic matching

- **[FAISS](https://github.com/facebookresearch/faiss)** `1.7.0+` - Vector similarity search
  - Facebook AI Similarity Search
  - IndexFlatIP for exact cosine similarity
  - Efficient nearest neighbor search
  - CPU-optimized version (faiss-cpu)

- **[scikit-learn](https://scikit-learn.org/)** `1.3.0+` - Machine learning utilities
  - Data preprocessing
  - Feature scaling
  - Metric calculations

### Data Processing
- **[pandas](https://pandas.pydata.org/)** `2.0.0+` - Data manipulation and analysis
  - DataFrame operations
  - CSV generation
  - Data filtering and sorting

- **[NumPy](https://numpy.org/)** `1.24.0+` - Numerical computing
  - Array operations
  - Mathematical functions
  - Vector operations for embeddings

### Configuration & Utilities
- **[PyYAML](https://pyyaml.org/)** `6.0+` - YAML parsing
  - Configuration file handling
  - Metadata management

### Python Version
- **Python** `3.8+` (tested on `3.10`, `3.11`)
  - Type hints support
  - Modern syntax features
  - Pathlib for file handling

### Development Tools
- **Virtual Environment** - Isolated dependency management
- **pip** - Package installation and management

### Architecture Patterns
- **Modular Design** - Separate modules for retrieval, ranking, reasoning
- **Session State** - Streamlit session state for data persistence
- **Progress Callbacks** - Real-time pipeline progress tracking
- **Caching** - Embeddings cached to disk for performance

### Performance Optimizations
- **Embedding Cache** - Pre-computed embeddings stored in `.npy` format
- **Lazy Loading** - Models loaded only when needed
- **Batch Processing** - Efficient batch embedding generation
- **Index Optimization** - FAISS flat index for exact search

---

## 🚀 Features

- 🔍 **Semantic Search**: FAISS + sentence-transformers (`all-MiniLM-L6-v2`)
- ⚖️ **Multi-Signal Scoring**: 5 weighted components (semantic, skills, experience, behavioral, education)
- 💬 **Auto Reasoning**: Rule-based explanations for each ranking decision
- 🌐 **Streamlit Interface**: Modern, interactive web UI
- 📊 **Real-time Progress**: Live pipeline execution tracking
- 📁 **Dataset Upload**: Support for JSON, JSONL, and JSONL.GZ files
- 📈 **Interactive Results**: Filterable table with detailed candidate profiles
- 📥 **CSV Export**: Challenge-compliant submission format

---

## 📋 Requirements

- **Python**: 3.8+ (tested on 3.10)
- **OS**: Windows/Linux/macOS
- **Memory**: 4GB+ RAM (8GB recommended)
- **Storage**: 2GB+ free space

---

## 🛠️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/redrob-ai-main.git
cd redrob-ai-main
```

Or download and extract the ZIP file, then navigate to the folder.

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux/macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

You should see `(.venv)` in your terminal prompt.

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This will install:
- Streamlit (web interface)
- sentence-transformers (ML embeddings)
- FAISS-CPU (vector search)
- pandas, numpy (data processing)
- scikit-learn (ML utilities)
- PyYAML (configuration)

**Note**: First install downloads ~500MB of dependencies and ML models. This is normal.

### 4. Verify Installation

Test that all components are working:

```bash
python test_app.py
```

This will test:
- ✓ All Python imports
- ✓ Data loading
- ✓ ML models (sentence-transformers)
- ✓ FAISS vector search
- ✓ Default job description

Expected output:
```
✅ All tests passed! Your setup is ready.
```

Or check Streamlit version:

```bash
streamlit --version
```

Should show: `Streamlit, version 1.28.0` (or similar)

---

## 🎯 Running the Application

### Start the Streamlit App

```bash
streamlit run streamlit_app.py
```

The application will automatically open in your default browser at:
```
http://localhost:8501
```

If it doesn't open automatically, manually visit the URL shown in the terminal.

### Stop the Application

Press `Ctrl + C` in the terminal.

---

## 📖 How to Use

### Option 1: Use Sample Data (Quick Test)

1. **Start the app**: `streamlit run streamlit_app.py`
2. **Click** "📌 Use Default JD" to load the default job description
3. **Click** "🚀 Run Pipeline"
4. **Wait** ~20-30 seconds for processing
5. **View** results in the "📊 Results" tab
6. **Download** CSV using "📥 Download Submission CSV"

### Option 2: Upload Custom Dataset

1. **Start the app**
2. **Sidebar** → Click "Upload candidate dataset"
3. **Select** your `.json`, `.jsonl`, or `.jsonl.gz` file
4. **Enter** your job description (or use default)
5. **Click** "🚀 Run Pipeline"
6. **View** and download results

### Option 3: Command Line Interface

For CLI usage without the web interface:

```bash
# Default job description and sample data
python main.py

# Custom job description
python main.py --jd "Your job description here"

# Job description from file
python main.py --jd-file job_description.txt

# Specify number of top candidates
python main.py --top 50
```

Output will be saved to `outputs/submission.csv`

---

## 📂 Project Structure

```
redrob-ai-main/
├── streamlit_app.py          # Main Streamlit application
├── main.py                   # CLI interface and pipeline functions
├── requirements.txt          # Python dependencies
├── README.md                 # This file
│
├── .streamlit/
│   └── config.toml          # Streamlit configuration
│
├── retrieval/
│   └── __init__.py          # Semantic search (FAISS)
│
├── ranking/
│   └── __init__.py          # Multi-signal scoring
│
├── reasoning/
│   └── __init__.py          # Explanation generation
│
├── outputs/
│   └── __init__.py          # CSV output generation
│   └── submission.csv       # Generated results
│
├── data/
│   ├── candidate_profiles.json      # Processed profiles
│   ├── embeddings_cache.npy        # Cached embeddings
│   └── candidate_ids_cache.json    # ID mapping
│
├── preprocessing/
│   └── build_candidate_profiles.py  # Profile generation
│
└── [PUB] India_runs_data_and_ai_challenge/
    └── India_runs_data_and_ai_challenge/
        ├── sample_candidates.json   # Sample dataset
        └── validate_submission.py   # Validation script
```

---

## 🔧 Configuration

### Multi-Signal Scoring Weights

Edit `ranking/__init__.py` to adjust scoring:

```python
WEIGHTS = {
    "semantic":    0.35,  # Job description similarity
    "skills":      0.25,  # Technical skill match
    "experience":  0.15,  # Years of experience fit
    "behavioral":  0.15,  # Platform engagement
    "education":   0.10,  # Institution tier
}
```

### Retrieval Parameters

Edit `retrieval/__init__.py` for search tuning:

```python
TOP_K_RETRIEVAL = 300              # Candidates to retrieve
EMBEDDING_MODEL = "all-MiniLM-L6-v2"  # Model name
```

### Streamlit Configuration

Edit `.streamlit/config.toml` for UI settings:

```toml
[theme]
primaryColor = "#7c3aed"
backgroundColor = "#ffffff"

[server]
maxUploadSize = 500  # MB
```

---

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError"

**Solution**: Ensure virtual environment is activated and dependencies installed
```bash
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

### Issue: "Port 8501 already in use"

**Solution**: Kill existing Streamlit process or use different port
```bash
streamlit run streamlit_app.py --server.port 8502
```

### Issue: "Out of memory"

**Solution**: Use smaller dataset or increase system RAM
- Reduce top_k in retrieval (e.g., 100 instead of 300)
- Use sample dataset for testing
- Close other applications

### Issue: "FAISS import error"

**Solution**: Reinstall FAISS
```bash
pip uninstall faiss-cpu
pip install faiss-cpu
```

### Issue: "Embeddings take too long"

**Solution**: Pre-compute and cache embeddings
```bash
python preprocessing/build_candidate_profiles.py
```

This creates cached embeddings for faster subsequent runs.

### Issue: "Unicode encoding errors" (Windows)

**Solution**: Set UTF-8 encoding
```bash
set PYTHONIOENCODING=utf-8
streamlit run streamlit_app.py
```

---

## 📊 Dataset Requirements

### Format

- **Supported**: `.json`, `.jsonl`, `.jsonl.gz`
- **Structure**: Array of candidate objects
- **Required field**: Each candidate must have `candidate_id`

### Sample Dataset

A sample dataset with 50 candidates is included at:
```
[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/sample_candidates.json
```

### Large Dataset

For the full 100K dataset:
1. Download `candidates.jsonl.gz` from challenge portal
2. Place in project root or upload via Streamlit interface

---

## 🎓 How It Works

### Pipeline Stages

1. **Load Data** → Parse candidate JSON files
2. **Semantic Retrieval** → FAISS vector search finds top 300 relevant candidates
3. **Multi-Signal Ranking** → Composite scoring using 5 factors
4. **Reasoning** → Generate human-readable explanations
5. **Save CSV** → Export challenge-compliant submission

### Scoring Algorithm

**Composite Score** = (Weighted Sum of Components) × Availability Multiplier + Bonuses

**Components**:
- Semantic: Cosine similarity with job description (35%)
- Skills: Technical skill matching with proficiency (25%)
- Experience: Years of experience fit (15%)
- Behavioral: Response rates, completeness (15%)
- Education: Institution tier quality (10%)

**Multipliers**:
- Availability: Notice period and open-to-work status
- Bonuses: GitHub activity, assessments, verifications

---

## 📈 Performance

- **Processing Time**: ~10-30 seconds for 5K candidates
- **Memory Usage**: ~2-4GB RAM
- **First Run**: 30-60 seconds (downloads ML models)
- **Subsequent Runs**: Faster (cached embeddings)

### Optimization Tips

1. **Pre-compute embeddings**: Run `python preprocessing/build_candidate_profiles.py`
2. **Use sample data** for development: Faster iteration
3. **Adjust top_k**: Lower value = faster retrieval
4. **Close other apps**: Free up RAM

---

## ✅ Validation

To validate your submission CSV:

```bash
python "[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/validate_submission.py" outputs/submission.csv
```

Expected output: `Submission is valid.`

### CSV Format

- **Columns**: `candidate_id`, `rank`, `score`, `reasoning`
- **Rows**: Exactly 100 (ranks 1-100)
- **IDs**: Format `CAND_XXXXXXX`
- **Scores**: Non-increasing, float values
- **Reasoning**: Text explanation

---

## 🚀 Deployment

### Deploy to Streamlit Cloud (Free)

1. **Push to GitHub**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
   git push -u origin main
   ```

2. **Deploy**:
   - Go to https://streamlit.io/cloud
   - Sign in with GitHub
   - Click "New app"
   - Select repository, branch `main`, file `streamlit_app.py`
   - Click "Deploy"

3. **Share**: Your app will be at `https://YOUR-APP.streamlit.app`

See `STREAMLIT_DEPLOY.md` for detailed deployment instructions.

---

---

## 🔧 Detailed Tech Stack

### Core Technologies

| Technology | Version | Purpose | Why Used |
|------------|---------|---------|----------|
| **Python** | 3.8+ | Programming Language | Excellent ML ecosystem, easy syntax |
| **Streamlit** | 1.28+ | Web Framework | Fast prototyping, interactive UI, no frontend code |
| **sentence-transformers** | 2.2+ | NLP Embeddings | State-of-art semantic text understanding |
| **FAISS** | 1.7+ | Vector Search | Fast similarity search, optimized by Facebook AI |
| **pandas** | 2.0+ | Data Processing | Industry standard for data manipulation |
| **NumPy** | 1.24+ | Numerical Computing | Fast array operations, linear algebra |
| **scikit-learn** | 1.3+ | ML Utilities | Metrics, preprocessing, utilities |
| **PyYAML** | 6.0+ | Configuration | Human-readable config files |

### ML Model Details

**sentence-transformers Model**: `all-MiniLM-L6-v2`
- **Size**: ~80MB
- **Speed**: ~3000 sentences/second on CPU
- **Dimensions**: 384
- **Architecture**: Based on Microsoft's MiniLM
- **Training**: Trained on 1B+ sentence pairs
- **Use Case**: Semantic similarity, information retrieval

### FAISS Index Configuration

- **Index Type**: `IndexFlatIP` (Inner Product)
- **Distance Metric**: Cosine similarity (via L2 normalization)
- **Search Type**: Exact search (brute force)
- **Performance**: Sub-millisecond for 5K vectors
- **Memory**: ~2MB for 5K 384-dim vectors

### Algorithm Components

1. **Semantic Retrieval** (retrieval/__init__.py)
   - Embedding generation
   - Vector normalization
   - FAISS index building
   - Top-K similarity search

2. **Multi-Signal Ranking** (ranking/__init__.py)
   - Composite scoring (5 components)
   - Weighted aggregation
   - Availability multiplier
   - Bonus calculations

3. **Reasoning Engine** (reasoning/__init__.py)
   - Rule-based template system
   - Proficiency sorting
   - Signal aggregation
   - Text generation

4. **Output Generation** (outputs/__init__.py)
   - CSV formatting
   - Score normalization
   - Validation checks

### Data Flow

```
User Input (JD)
    ↓
Embedding Generation (sentence-transformers)
    ↓
Vector Search (FAISS) → Top 300 candidates
    ↓
Multi-Signal Scoring (5 factors)
    ↓
Ranking & Sorting
    ↓
Reasoning Generation (rule-based)
    ↓
CSV Export (pandas)
```

### Performance Metrics

| Metric | Value | Notes |
|--------|-------|-------|
| Processing Time | 10-30s | For 5K candidates on CPU |
| Memory Usage | 2-4GB | Peak during embedding |
| First Load | 30-60s | Model download |
| Embedding Speed | ~100 docs/s | CPU-based |
| Search Latency | <10ms | For 5K vectors |
| Cache Size | ~50MB | For 5K embeddings |

### Dependencies Tree

```
streamlit_app.py
├── streamlit (UI)
├── main.py (pipeline)
│   ├── retrieval/ (FAISS, sentence-transformers)
│   ├── ranking/ (scikit-learn, numpy)
│   ├── reasoning/ (rule-based)
│   └── outputs/ (pandas, csv)
└── data/ (NumPy arrays)
```

### System Requirements

**Minimum**:
- CPU: 2 cores
- RAM: 4GB
- Storage: 2GB
- Python: 3.8+

**Recommended**:
- CPU: 4+ cores
- RAM: 8GB+
- Storage: 5GB
- Python: 3.10+
- SSD for faster I/O

### Cloud Deployment Options

| Platform | Cost | RAM | CPU | Notes |
|----------|------|-----|-----|-------|
| **Streamlit Cloud** | Free | 1GB | 1 vCPU | Auto-deploy from GitHub |
| **Heroku** | $7/mo | 512MB | 1 vCPU | Hobby tier |
| **Railway** | Free | 512MB | Shared | 500hrs/month free |
| **Render** | Free | 512MB | Shared | Auto-sleep |
| **AWS EC2** | $5+/mo | 1GB+ | Variable | t2.micro eligible |

**Recommended**: Streamlit Cloud (free tier sufficient for demos)

---

## 📝 Example Usage

### Basic Workflow

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac

# 2. Start application
streamlit run streamlit_app.py

# 3. Use the web interface:
#    - Click "Use Default JD"
#    - Click "Run Pipeline"
#    - Wait for results
#    - Download CSV

# 4. Stop application
# Press Ctrl+C
```

### Advanced Usage

```bash
# CLI with custom job description
python main.py --jd "Senior Data Scientist with 5+ years..."

# CLI with file input
python main.py --jd-file my_job_description.txt --top 50

# Pre-compute embeddings for faster runs
python preprocessing/build_candidate_profiles.py
```

---

## 🤝 Contributing

### Development Setup

```bash
# Clone and setup
git clone https://github.com/YOUR_USERNAME/redrob-ai-main.git
cd redrob-ai-main
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# Make changes
# Test locally
streamlit run streamlit_app.py

# Commit changes
git add .
git commit -m "Your change description"
git push
```

---

## 📄 License

MIT License - Built for India Runs Data & AI Challenge

---

## 🆘 Support

### Common Commands

```bash
# Activate environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac

# Run Streamlit app
streamlit run streamlit_app.py

# Run CLI
python main.py

# Pre-compute embeddings
python preprocessing/build_candidate_profiles.py

# Validate output
python "[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/validate_submission.py" outputs/submission.csv
```

### Need Help?

1. Check this README for common issues
2. See `STREAMLIT_DEPLOY.md` for deployment help
3. Review code comments in `streamlit_app.py`
4. Check Streamlit docs: https://docs.streamlit.io

---

## 🎯 Quick Start

**TL;DR** - Get running in 3 commands:

```bash
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Then visit http://localhost:8501 in your browser!

---

**Built with ❤️ for the India Runs Data & AI Challenge**

🤖 **Ready to rank candidates intelligently!**
