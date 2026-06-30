# RedRob AI Recruiter

**Hackathon submission for the India Runs Data & AI Challenge** — Intelligent Candidate Discovery & Ranking System.

## 🚀 Overview

An end-to-end ML pipeline that intelligently ranks candidates against job descriptions using multi-signal composite scoring with semantic retrieval. Built for the hackathon challenge requiring exactly 100 ranked candidates in CSV format.

### Pipeline Architecture

```
Raw Candidates → Semantic Retrieval → Multi-Signal Ranking → AI Reasoning → CSV Output
     (100K)           (FAISS)            (Composite)         (Rules)      (100 rows)
```

**Key Features:**
- 🔍 **Semantic Search**: FAISS + sentence-transformers (`all-MiniLM-L6-v2`)
- ⚖️ **Multi-Signal Scoring**: 5 weighted components (semantic, skills, experience, behavioral, education)
- 💬 **Auto Reasoning**: Rule-based explanations for each ranking decision
- 🌐 **Web Interface**: Modern UI with drag & drop dataset upload
- ✅ **Validation Ready**: Challenge-compliant CSV format

## 📋 Requirements

### System Requirements
- **Python**: 3.8+ (tested on 3.10)
- **OS**: Windows/Linux/macOS
- **Memory**: 4GB+ RAM (8GB recommended for 100K dataset)
- **Storage**: 2GB+ free space

### Dependencies
All dependencies are listed in `requirements.txt` and will be installed automatically.

**Key libraries:**
- `sentence-transformers` - Semantic embeddings
- `faiss-cpu` - Vector similarity search  
- `flask` - Web application framework
- `numpy`, `pandas` - Data processing
- `scikit-learn` - ML utilities

## 🛠️ Installation & Setup

### 1. Clone Repository
```bash
git clone <repository-url>
cd redrob-ai-main
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/macOS  
python -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Build Candidate Profiles (First-time setup)
```bash
python preprocessing/build_candidate_profiles.py
```
*This processes raw candidate JSON into searchable text profiles and caches embeddings.*

## 🎯 Usage

### Option 1: Web Interface (Recommended)

#### Start the Web Application
```bash
python app.py
```
**Access at:** http://localhost:7860

#### Web Interface Features
1. **Dataset Upload**: Drag & drop `candidates.jsonl.gz` (100K dataset from hackathon portal)
2. **Job Description**: Paste target JD or use default ML Engineer description  
3. **Pipeline Execution**: Real-time progress tracking with live logs
4. **Results Viewer**: Interactive table with candidate details, scores, and reasoning
5. **Download & Validation**: Get `submission.csv` and validate compliance

### Option 2: Command Line Interface

#### Basic Usage (Sample Dataset)
```bash
python main.py
```
*Uses built-in default job description and sample dataset (50 candidates).*

#### Custom Job Description
```bash
python main.py --jd "We are looking for a Senior Data Scientist with 5+ years..."
```

#### Job Description from File
```bash
python main.py --jd-file job_description.txt
```

#### Custom Output Size
```bash
python main.py --top 50
```

## 📊 Dataset Requirements

### For Hackathon Submission
- **Required**: `candidates.jsonl.gz` (100K candidates from hackathon portal)
- **Format**: JSONL with gzip compression
- **Size**: ~100MB compressed
- **Placement**: Upload via web interface or place in project root

### Sample Dataset (Development)
- **Included**: 50 candidates in `sample_candidates.json`
- **Location**: `[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/`
- **Purpose**: Testing and development only

## 📁 Project Structure

```
redrob-ai-main/
├── app.py                          # Flask web application
├── main.py                         # CLI entry point
├── requirements.txt                # Python dependencies
├── README.md                       # This file
│
├── retrieval/                      # Semantic search module
│   └── __init__.py                # FAISS implementation
│
├── ranking/                        # Multi-signal scoring
│   └── __init__.py                # Composite ranking algorithm
│
├── reasoning/                      # AI explanation generator  
│   └── __init__.py                # Rule-based reasoning
│
├── outputs/                        # CSV output generation
│   ├── __init__.py                # Challenge-format CSV writer
│   └── submission.csv             # Generated submission file
│
├── preprocessing/                  # Data preparation
│   └── build_candidate_profiles.py # Profile text generation
│
├── data/                          # Cached data
│   ├── candidate_profiles.json    # Processed profiles
│   └── embeddings_cache.npy      # Pre-computed embeddings
│
├── templates/                     # Web UI templates
│   └── index.html                # Main interface
│
└── [PUB] India_runs_data_and_ai_challenge/  # Hackathon materials
    └── India_runs_data_and_ai_challenge/
        ├── validate_submission.py  # Official validator
        ├── sample_candidates.json  # Sample dataset
        └── submission_spec.docx   # Challenge specification
```

## 🔧 Configuration

### Multi-Signal Scoring Weights
Edit `ranking/__init__.py` to adjust scoring components:

```python
WEIGHTS = {
    "semantic":    0.35,  # Job description similarity
    "skills":      0.25,  # Technical skill match
    "experience":  0.15,  # Years of experience fit
    "behavioral":  0.15,  # Platform engagement signals
    "education":   0.10,  # Institution tier quality
}
```

### Retrieval Parameters
Modify `retrieval/__init__.py` for search tuning:

```python
# Vector search configuration
TOP_K_RETRIEVAL = 300      # Candidates to retrieve for ranking
EMBEDDING_MODEL = "all-MiniLM-L6-v2"  # Sentence transformer model
```

## ✅ Validation & Submission

### Validate Submission
```bash
python "[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/validate_submission.py" outputs/submission.csv
```

### Validation Requirements
- **Format**: CSV with header `candidate_id,rank,score,reasoning`
- **Rows**: Exactly 100 data rows (ranks 1-100)
- **IDs**: Format `CAND_XXXXXXX` (7 digits)  
- **Scores**: Non-increasing by rank, float values
- **Reasoning**: Text explanation for each candidate

### Expected Output
```
Submission is valid.
```

## 🐛 Troubleshooting

### Common Issues

#### 1. Validation Fails: "found X, expected 100 rows"
**Cause**: Insufficient candidates in dataset  
**Solution**: Upload full 100K dataset via web interface

#### 2. Unicode Encoding Errors  
**Cause**: Windows console encoding  
**Solution**: Use web interface or set `PYTHONIOENCODING=utf-8`

#### 3. Out of Memory Errors
**Cause**: Large dataset processing  
**Solution**: Reduce `top_k` retrieval or increase system RAM

#### 4. Module Not Found: faiss
**Cause**: FAISS not installed  
**Solution**: `pip install faiss-cpu`

#### 5. Slow Embedding Generation
**Cause**: First-time model download  
**Solution**: Wait for sentence-transformers model cache (one-time)

### Performance Optimization

#### For Large Datasets (100K+)
```bash
# Pre-cache embeddings to avoid recomputation
python preprocessing/build_candidate_profiles.py

# Use web interface for better memory management
python app.py
```

#### For Development
```bash
# Use sample dataset for faster iteration
python main.py --top 10
```

## 📈 Algorithm Details

### Retrieval Stage
1. **Text Processing**: Convert candidate JSON to searchable profiles
2. **Embedding**: Generate vectors using sentence-transformers
3. **Indexing**: Build FAISS index for similarity search  
4. **Search**: Cosine similarity → top 300 candidates

### Ranking Stage
**Multi-signal composite score:**

- **Semantic (35%)**: Job description similarity via embeddings
- **Skills (25%)**: Technical skill matching with proficiency weighting
- **Experience (15%)**: Years of experience fit with over/under-qualification penalties  
- **Behavioral (15%)**: Platform engagement (response rates, completeness)
- **Education (10%)**: Institution tier quality (Tier-1 to Tier-4)

**Availability multiplier**: Notice period and open-to-work status  
**Bonus factors**: GitHub activity, assessments, verifications

### Reasoning Stage  
Rule-based explanations mentioning:
- Key matching skills and technologies
- Experience level and career progression  
- Platform engagement metrics
- Availability and notice period
- Education background and certifications

## 🎉 Example Results

### Top Candidate Example
```csv
candidate_id,rank,score,reasoning
CAND_0000031,1,0.6126,"Recommendation Systems Engineer with 6.0 yrs exp; skills: Embeddings, Pinecone, Hugging Face Transformers, Sentence Transformers; recruiter response 91%; open to work; 60d notice; GitHub 33/100; tier-2 institution."
```

### Pipeline Execution Log
```
[1/4] 🔍 RETRIEVAL
✅ Loading cached embeddings from disk...
🔍 Embedding job description...
✅ Retrieved top 300 candidates (best score: 0.7602)

[2/4] ⚖️ RANKING (300 candidates)  
🧠 Extracting required skills from job description...
Found 32 skill keywords: recommendation systems, machine learning, embeddings...
✅ Ranking done. Best candidate: CAND_0000031 (score=0.6126)

[3/4] 💬 REASONING (100 candidates)
✅ Reasoning generated.

[4/4] 💾 SAVING
✅ Saved 100 rows to outputs/submission.csv (score range: 0.6126 - 0.2675)
```

## 🤝 Contributing

### Development Setup
```bash
# Install development dependencies
pip install -r requirements.txt

# Run tests
python -m pytest tests/

# Code formatting  
black . --line-length 88
```

### Code Structure
- **Modular Design**: Separate retrieval, ranking, reasoning, and output modules
- **Progress Callbacks**: Real-time logging throughout pipeline  
- **Error Handling**: Graceful failure modes with informative messages
- **Caching**: Embeddings cached to disk for performance

## 📄 License

This project is developed for the India Runs Data & AI Challenge hackathon submission.

## 🆘 Support

For issues and questions:
1. Check troubleshooting section above
2. Review validation requirements in challenge specification  
3. Ensure full 100K dataset is uploaded for hackathon submission
4. Verify all dependencies are installed correctly

---

**Ready to rank candidates intelligently! 🎯**