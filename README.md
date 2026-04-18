# 🤖 AI Job Analyzer & Resume Tailoring Engine

An end-to-end AI-powered application that analyzes job descriptions and generates structured insights to help tailor resumes and improve job targeting efficiency.

Built with a focus on **real-world business impact**, combining NLP, automation, and data-driven decision support.

---

## 🚀 Overview

Job searching often involves manually reviewing job descriptions, extracting key requirements, and tailoring resumes — a time-consuming and repetitive process.

This project automates that workflow by:

* Parsing job descriptions using AI
* Extracting structured insights (skills, responsibilities, keywords)
* Generating recommendations for resume optimization

---

## 💡 Key Features

* 🔍 **Job Description Analysis**

  * Extracts key skills, tools, and qualifications
  * Identifies role expectations and responsibilities

* 📊 **Structured Output**

  * Converts unstructured text → structured JSON format
  * Enables downstream analytics or automation

* ✍️ **Resume Tailoring Recommendations**

  * Suggests improvements aligned with job requirements
  * Bridges gap between candidate profile and job expectations

* ⚡ **Automation**

  * Reduces manual analysis effort significantly
  * Designed for scalability across multiple job applications

---

## 🛠️ Tech Stack

* **Python**
* **OpenAI API (LLM-based NLP)**
* **Streamlit** (for UI)
* **Pydantic** (structured output parsing)
* **Environment-based configuration (.env)**

---

## 📂 Project Structure

```
ai-job-analyzer/
│
├── app/
│   ├── parser.py          # Job description parsing logic
│   ├── writer.py          # Resume tailoring logic
│   ├── models.py          # Structured data models
│   ├── prompts.py         # LLM prompts
│   └── config.py          # Environment config
│
├── streamlit_app.py       # Frontend interface
├── test_writer.py         # Testing script
├── requirements.txt
├── .env.example           # Environment variable template
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-job-analyzer.git
cd ai-job-analyzer
```

### 2. Create virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate   # Mac/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Add your API key inside `.env`:

```
OPEN_API_KEY=your_api_key_here
MODEL_NAME=gpt-4.1-mini
```

---

## ▶️ Running the Application

### Run Streamlit app:

```bash
streamlit run streamlit_app.py
```

---

## 📈 Business Impact

* ⏱️ Reduces manual job analysis effort
* 📊 Enables structured decision-making for job targeting
* 🎯 Improves resume-job alignment using AI-driven insights

---

## 🔒 Security Best Practices

* Sensitive data is stored using environment variables
* `.env` is excluded from version control
* `.env.example` is provided for reproducibility

---

## 📌 Future Enhancements

* Multi-job comparison dashboard
* Integration with LinkedIn job scraping
* Resume scoring system
* ML-based job matching engine
* Batch processing for job applications

---

## 👤 Author

**Manas Joshi**
Pricing & Revenue Analytics | AI & Data Science Enthusiast

---

## ⭐ Why This Project Matters

This project demonstrates:

* Real-world application of LLMs
* End-to-end system design (backend + UI)
* Strong focus on business impact and automation
* Practical use case in recruitment analytics and decision science

---
