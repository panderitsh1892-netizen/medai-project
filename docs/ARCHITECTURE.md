# System Architecture

## Architecture Pattern
We are utilizing a **Modular Monolith** with decoupled background workers.

### 1. Client Layer (React SPA)
Handles user state, routing, and UI. Communicates with the backend via REST and WebSockets (for streaming AI responses).

### 2. API Layer (FastAPI)
The central gateway. Handles Authentication (JWT), route protection, and request validation. Offloads heavy lifting to the Worker Layer.

### 3. Data Storage Layer
- **PostgreSQL:** Relational data (Users, Chat History, Document Metadata).
- **Qdrant:** Vector database for document embeddings (RAG).
- **Redis:** Message broker for Celery and caching layer.

### 4. Background Worker Layer (Celery)
Handles asynchronous tasks:
- PDF Parsing / OCR
- Embedding Generation
- Periodic tasks (e.g., cleanup)

### 5. AI Orchestration Layer (LangGraph)
Manages the state of multi-agent workflows. Handles routing queries to the correct tool (e.g., retrieving from Qdrant vs. calling a Drug Interaction API).