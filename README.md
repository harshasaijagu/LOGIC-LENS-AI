# LogicLens AI

LogicLens AI helps you **see the logic behind the code**.

It combines:
- A Vue frontend for writing code, viewing diagrams, and asking questions
- A FastAPI backend that orchestrates LLM calls for summaries and flowcharts
- Mermaid-based visualization for logic flow understanding

## Repository Structure

```text
logic-lens-ai/
  server/
    app.py
    agents/
    core/
    llm/
    requirements.txt
  ui/
    src/
    package.json
    vite.config.js
```

## High-Level Architecture

```mermaid
flowchart LR
  User[User] --> UI[Vue UI]
  UI -->|POST /flow| API[FastAPI Server]
  UI -->|POST /chat| API
  API --> SummaryAgent[Summary Agent]
  API --> FlowchartAgent[Flowchart Agent]
  API --> TutorChatAgent[Tutor Chat Agent]
  SummaryAgent --> LLM[LLM Client]
  FlowchartAgent --> LLM
  TutorChatAgent --> LLM
  FlowchartAgent --> MermaidUtils[Mermaid Normalizer]
  API --> UI
```

## Runtime Flow

### 1) Flow Generation

```mermaid
flowchart TD
  A[User submits Python code] --> B[POST /flow]
  B --> C[SummaryAgent creates step-by-step summary]
  C --> D[FlowchartAgent requests Mermaid JSON]
  D --> E[Mermaid normalized for rendering]
  E --> F[Response contains summary and mermaid]
  F --> G[UI renders summary and flowchart]
```

### 2) Chat Guidance

```mermaid
flowchart TD
  A[User asks question] --> B[POST /chat with messages and context]
  B --> C[TutorChatAgent builds contextual system prompt]
  C --> D[LLM generates answer]
  D --> E[UI appends assistant reply]
```

## Quick Start

### Backend

```bash
cd server
python3 -m pip install -r requirements.txt
export OPENAI_API_KEY="your-key"
uvicorn app:app --host 0.0.0.0 --port 8000
```

### Frontend

```bash
cd ui
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000).

## Key Notes

- Frontend supports **light/dark mode toggle** with persisted preference.
- Backend expects `OPENAI_API_KEY` in environment.
- Mermaid diagram rendering is done in the UI; backend returns Mermaid code text.
