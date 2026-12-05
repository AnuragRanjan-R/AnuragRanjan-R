<h1 align="center">Anurag Ranjan</h1>

<p align="center">
  <b>Full-stack engineer building LLM-powered products</b><br/>
  RAG systems · AI agents · Next.js + FastAPI backends
</p>

<p align="center">
  <a href="https://github.com/AnuragRanjan-R?tab=followers"><img src="https://img.shields.io/github/followers/AnuragRanjan-R?label=Followers&style=flat-square&logo=github&color=0969da" alt="followers"/></a>
  <img src="https://komarev.com/ghpvc/?username=AnuragRanjan-R&style=flat-square&color=0969da&label=Profile+views" alt="profile views"/>
</p>

---

## What I do

I build end-to-end applications where an LLM sits in the middle of a real workflow: a RAG pipeline over documents, an agent that researches and writes, or a voice assistant that actually sends the WhatsApp message. I own the whole stack, from the React/Next.js UI to the FastAPI service to the vector store behind it.

- **LLM apps & RAG** — retrieval pipelines with chunking, embeddings, reranking and source citations (ChromaDB, LangChain, Groq, OpenAI, Claude)
- **AI agents** — ReAct-style agents with tool use, web search and structured output
- **Full-stack** — Next.js App Router, TypeScript, Tailwind, shadcn/ui on the front; FastAPI, Django REST and Node/Express on the back
- **Applied ML** — audio feature engineering and classical ML for speech tasks, speech-to-text with PyTorch/Transformers
- **Shipping** — Docker, Prisma/SQLAlchemy, JWT auth, Clerk, deployments on Vercel

## Tech stack

<p>
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white"/>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black"/>
  <img src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white"/>
  <img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB"/>
  <img src="https://img.shields.io/badge/Tailwind-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white"/>
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white"/>
  <img src="https://img.shields.io/badge/Django_REST-092E20?style=flat-square&logo=django&logoColor=white"/>
  <img src="https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white"/>
  <img src="https://img.shields.io/badge/Express-000000?style=flat-square&logo=express&logoColor=white"/>
</p>
<p>
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white"/>
  <img src="https://img.shields.io/badge/ChromaDB-FF6F00?style=flat-square&logoColor=white"/>
  <img src="https://img.shields.io/badge/Groq-F55036?style=flat-square&logoColor=white"/>
  <img src="https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white"/>
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white"/>
  <img src="https://img.shields.io/badge/HuggingFace-FFD21E?style=flat-square&logo=huggingface&logoColor=black"/>
  <img src="https://img.shields.io/badge/Prisma-2D3748?style=flat-square&logo=prisma&logoColor=white"/>
  <img src="https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat-square&logo=sqlalchemy&logoColor=white"/>
  <img src="https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white"/>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white"/>
  <img src="https://img.shields.io/badge/Vercel-000000?style=flat-square&logo=vercel&logoColor=white"/>
</p>

## Projects

### 🤖 Personal AI Automation Assistant
A private, voice- and text-driven assistant that acts on your behalf. Say *"remind me at 11 PM to start my assignment"* or *"email Riya the report is delayed by 2 days"* and it schedules the reminder, sends the WhatsApp message, or drafts and sends the email.
- Next.js chat UI with Clerk auth and a Prisma-backed message log
- Secured Next.js API layer that validates and forwards to a FastAPI backend
- Groq LLM for intent parsing; PyTorch/Transformers speech-to-text service
- `whatsapp-web.js` microservice for message delivery

### 📄 PDF Knowledge Q&A
Multi-document RAG system with cumulative memory across uploads, OCR for handwritten and scanned pages, and automatic flashcard generation per document.
- Pipeline: PyMuPDF + Tesseract → LangChain chunking → OpenAI embeddings → ChromaDB → reranker → LLM
- Every answer cites the source PDF and page; per-document delete and full memory reset
- FastAPI backend, Next.js + Tailwind frontend

### 🎓 [Megalith 2026 Chatbot](https://github.com/AnuragRanjan-R/Megalith-26-BOT)
RAG-powered Q&A assistant for a college tech fest, embedded as a widget on the fest website.
- FastAPI service with ChromaDB vector search over a curated Q&A dataset
- Groq-hosted LLM with configurable model and temperature, CORS-scoped to the site

### 🔊 [End-of-Turn Detection](https://github.com/AnuragRanjan-R/plivo-ml-23CE36014)
Predicts, for each pause in speech, whether the speaker has finished talking, using only audio before the pause so the model is fully causal.
- Hand-engineered prosodic features: energy slope, voiced-frame ratio, pitch trends, pause position
- Lifted AUC from **0.51 → 0.81 (English)** and **0.50 → 0.86 (Hindi)** over the baseline while cutting mean response delay from 1600 ms to 872 ms

### 🔍 [ReAct Research Agent](https://github.com/AnuragRanjan-R/ReAct-AI-agent)
A LangChain ReAct agent on Llama 3.3 70B that searches the web with Tavily, scrapes and cleans sources, and produces a structured, Pydantic-validated research report rendered to PDF.

### ✅ [Task Manager](https://github.com/AnuragRanjan-R/Task-Manager)
Full-stack task app with JWT auth, per-user task isolation, search and filtering.
- Next.js 14, TypeScript, shadcn/ui, Zustand, React Hook Form + Zod
- FastAPI, SQLAlchemy, Pydantic, SQLite (swappable to Postgres)

### 💬 [Chat Comments](https://github.com/AnuragRanjan-R/chat_comments_fnt) · [backend](https://github.com/AnuragRanjan-R/chat_comments)
Dockerized comment system with a Python API and a Next.js frontend, deployed on Vercel.

<details>
<summary>More</summary>

- [DRF-Project-1](https://github.com/AnuragRanjan-R/DRF-Project-1) — Django REST API with UUID keys, owner-only permissions, filtering and pagination
- [Workout-MERN](https://github.com/AnuragRanjan-R/Workout-MERN) — MERN workout tracker, [live](https://workout-mern.vercel.app)
- [news_ai](https://github.com/AnuragRanjan-R/news_ai) — FastAPI news aggregator with a React frontend
- [neetcode-submissions](https://github.com/AnuragRanjan-R/neetcode-submissions) — DSA practice in Python
</details>

## GitHub

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=AnuragRanjan-R&show_icons=true&theme=github_dark&hide_border=true&count_private=true" height="160" alt="stats"/>
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=AnuragRanjan-R&layout=compact&theme=github_dark&hide_border=true&count_private=true" height="160" alt="languages"/>
</p>
