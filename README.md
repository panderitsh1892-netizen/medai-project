# MedAI: Agentic Medical Research & Clinical Assistant

## Problem Statement
Healthcare professionals and patients struggle with information overload. Medical reports, clinical guidelines, and research papers are dense and siloed. MedAI bridges this gap by providing an intelligent, agent-driven platform to ingest, analyze, and chat with medical documents safely and accurately.

## High-Level Features
- Secure Patient, Doctor, and Admin portals.
- Document ingestion (PDFs, Images, Lab Reports) with OCR.
- Agentic Chat interface powered by LangGraph.
- RAG-based knowledge retrieval with citations.
- Background asynchronous processing for heavy AI tasks.

## Tech Stack
- **Frontend:** React, TypeScript, Tailwind, shadcn/ui
- **Backend:** FastAPI, PostgreSQL, SQLAlchemy
- **AI/Data:** LangGraph, Qdrant, OpenAI/Gemini, Unstructured
- **Infra:** Docker, Redis, Celery