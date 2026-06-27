# AI Resume Analyzer using LangChain + RAG

## Overview

AI Resume Analyzer is an intelligent resume evaluation system that uses LangChain, Runnable Pipelines, Retrieval-Augmented Generation (RAG), ChromaDB, HuggingFace Embeddings, and Groq LLM to analyze resumes against a repository of existing resumes.

The application performs semantic retrieval to find the most relevant resumes from a vector database and generates detailed feedback, ATS scoring, skill gap analysis, and personalized improvement suggestions.

---

## Features

- Upload Resume (PDF)
- Resume Parsing
- Resume Ingestion
- Vector Embedding
- Chroma Vector Database
- Semantic Resume Retrieval
- ATS Score
- Resume Similarity
- Skill Gap Analysis
- Resume Improvement Suggestions
- LangChain Runnable Pipeline
- Retrieval-Augmented Generation (RAG)
- Professional Report Generation

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Frontend | Streamlit |
| Framework | LangChain |
| Embedding | HuggingFace BAAI/bge-base-en-v1.5 |
| Vector Database | ChromaDB |
| LLM | Groq Llama 3.3 70B |
| Similarity | Sentence Transformers |
| Programming Language | Python |

---

## Folder Structure

AI-Resume-Analyzer/

├── app.py

├── config/

├── ingestion/

├── llm/

├── pipeline/

├── report/

├── utils/

├── resumes/

├── uploaded_resume/

├── chroma_db/

├── requirements.txt

├── .gitignore

├── .env

└── README.md

---

## Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Project

```bash
streamlit run app.py
```

---

## Workflow

1. Load 10 Sample Resumes
2. Extract Resume Text
3. Split into Chunks
4. Generate Embeddings
5. Store in ChromaDB
6. Upload User Resume
7. Convert User Resume into Embeddings
8. Retrieve Similar Resumes
9. Pass Retrieved Context to LLM
10. Generate ATS Report

---

## LLM Response

- Resume Summary
- ATS Score
- Similarity Score
- Missing Skills
- Resume Strengths
- Weaknesses
- Improvement Suggestions
- Final Recommendation

---

## Future Enhancements

- Multi Resume Comparison
- JD Matching
- Resume Ranking
- Resume Recommendation
- Cover Letter Generator
- Interview Question Generator