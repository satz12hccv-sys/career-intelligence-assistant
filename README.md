# Career Intelligence Assistant

An AI-powered career intelligence platform that analyzes resumes against job descriptions, identifies skill gaps, evaluates experience alignment, and generates personalized career insights.

## Project Overview

The Career Intelligence Assistant helps candidates understand how well their resumes match specific job opportunities.

Users can upload resumes and job descriptions, analyze matching skills, identify missing skills, and receive AI-generated explanations of their job fit.

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | Angular |
| Backend | Python, Django |
| API | Django REST Framework |
| Database | MySQL |
| GenAI | Ollama |
| LLM | Llama 3.2 (3B) |
| Resume Processing | PDFPlumber, Python-docx |

## Key Features

- Resume upload and text extraction.
- Job description upload and text extraction.
- Technical skill identification.
- Resume and job description matching.
- Missing skill identification.
- Candidate experience evaluation.
- Job match percentage calculation.
- AI-generated job matching explanation using Ollama.

## Project Architecture

```text
Career Intelligence Assistant
          |
          v
    Angular Frontend
          |
          v
    Django REST API
          |
          v
    Resume & JD Processing
          |
          v
    Skill Matching Engine
          |
          v
    Experience Evaluation
          |
          v
    GenAI Explanation
     (Ollama / Llama 3.2)
          |
          v
       MySQL
```

## Project Structure

```text
career-intelligence/
│
├── frontend/
│   └── Angular application
│
├── backend/
│   ├── config/
│   ├── resumes/
│   ├── jobs/
│   ├── manage.py
│   └── requirements.txt
│
├── .gitignore
└── README.md
```

## Prerequisites

- Python
- Node.js and npm
- Angular CLI
- MySQL Server
- Git
- Ollama

## Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create and activate a virtual environment if you don't already have one:

```bash
python -m venv .venv
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your MySQL database and Django environment settings.

Run migrations:

```bash
python manage.py migrate
```

Start the Django server:

```bash
python manage.py runserver
```

Backend URL:

```text
http://localhost:8000/
```

## Frontend Setup

Navigate to the Angular application:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the Angular application:

```bash
ng serve
```

Frontend URL:

```text
http://localhost:4200/
```

## GenAI Setup

Install Ollama from:

https://ollama.com/

Download the model:

```bash
ollama pull llama3.2:3b
```

Run the model:

```bash
ollama run llama3.2:3b
```

The Django backend communicates with Ollama to generate contextual explanations from the existing resume matching results.

## Future Enhancements

- Retrieval-Augmented Generation (RAG).
- Agentic AI workflow orchestration using LangGraph.
- Model Context Protocol (MCP) server and tool integrations.
- Secure enterprise API and knowledge-system integrations.
- Cloud deployment.

## Project Status

Currently under development.

## Author

Career Intelligence Assistant — Full Stack and Generative AI learning project.
