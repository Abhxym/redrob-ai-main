---
title: RedRob AI Recruiter
emoji: 🤖
colorFrom: purple
colorTo: blue
sdk: docker
pinned: false
license: mit
app_port: 7860
---

# RedRob AI Recruiter 🤖

**Intelligent Candidate Discovery & Ranking System** - Built for the India Runs Data & AI Challenge

## 🚀 Quick Start

This Space provides an end-to-end ML pipeline that intelligently ranks candidates against job descriptions using multi-signal composite scoring with semantic retrieval.

### Features

- 🔍 **Semantic Search**: FAISS + sentence-transformers (`all-MiniLM-L6-v2`)
- ⚖️ **Multi-Signal Scoring**: 5 weighted components (semantic, skills, experience, behavioral, education)
- 💬 **Auto Reasoning**: Rule-based explanations for each ranking decision
- 🌐 **Web Interface**: Modern UI with drag & drop dataset upload
- ✅ **Validation Ready**: Challenge-compliant CSV format

## 📋 How to Use

1. **Upload Dataset** (optional): Drag & drop your `candidates.jsonl.gz` file or use the included sample data
2. **Job Description**: Paste your job description or use the default ML Engineer JD
3. **Run Pipeline**: Click "Run Pipeline" and watch real-time progress
4. **Review Results**: View ranked candidates with detailed scoring breakdown
5. **Download**: Get your `submission.csv` file

## 🏗️ Architecture

```
Raw Candidates → Semantic Retrieval → Multi-Signal Ranking → AI Reasoning → CSV Output
     (100K)           (FAISS)            (Composite)         (Rules)      (100 rows)
```

### Pipeline Stages

1. **LOAD DATA**: Process candidate profiles and cache embeddings
2. **RETRIEVE**: FAISS semantic search to narrow down top 300 candidates
3. **RANK**: Multi-signal composite scoring with availability multiplier
4. **REASON**: Generate human-readable explanations
5. **SAVE CSV**: Output challenge-compliant submission file

## 🔧 Multi-Signal Scoring

The ranking algorithm uses weighted composite scoring:

- **Semantic (35%)**: Job description similarity via embeddings
- **Skills (25%)**: Technical skill matching with proficiency weighting
- **Experience (15%)**: Years of experience fit with over/under-qualification penalties
- **Behavioral (15%)**: Platform engagement (response rates, completeness)
- **Education (10%)**: Institution tier quality (Tier-1 to Tier-4)

Plus availability multiplier and bonus factors (GitHub activity, assessments, verifications).

## 📊 Dataset Requirements

- **Format**: JSON, JSONL, or JSONL.GZ
- **Size**: Up to 512MB
- **Structure**: Each candidate must have a `candidate_id` field

Sample dataset (50 candidates) is included for testing.

## 🛠️ Technical Stack

- **Backend**: Python 3.10, Flask
- **ML**: sentence-transformers, FAISS, scikit-learn
- **Data**: pandas, numpy
- **Frontend**: Modern HTML/CSS/JS with responsive design

## 📈 Performance

- **Speed**: ~10-30 seconds for 5K candidates on CPU
- **Memory**: 4GB+ RAM recommended
- **Scalability**: Handles 100K+ candidates efficiently
- **Caching**: Embeddings cached for instant re-runs

## 🎯 Output Format

CSV with columns: `candidate_id, rank, score, reasoning`

Example:
```csv
candidate_id,rank,score,reasoning
CAND_0000031,1,0.6126,"ML Engineer with 6.0 yrs exp; skills: PyTorch, NLP; response rate 91%; 30d notice"
```

## 📝 License

MIT License - Built for India Runs Data & AI Challenge

## 🆘 Support

For issues or questions about this Space, please check the project documentation or open an issue on GitHub.

---

**Ready to rank candidates intelligently! 🎯**
