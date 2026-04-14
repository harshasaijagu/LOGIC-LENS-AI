# LogicLens AI Backend

The backend is a FastAPI service that transforms Python code into:
- A readable step-by-step summary
- A Mermaid flowchart
- Context-aware chat answers grounded in the code and generated artifacts

## Folder Structure

```text
server/
  app.py                  # FastAPI entrypoint and routes
  requirements.txt        # Python dependencies
  agents/
    summary_agent.py      # Summary generation orchestration
    flowchart_agent.py    # Mermaid generation orchestration + JSON extraction
    tutor_chat_agent.py   # Chat response orchestration
  core/
    config.py             # App constants and env config
    prompt_library.py     # System prompt templates
    mermaid_utils.py      # Mermaid normalization utilities
  llm/
    base.py               # LLM abstraction interface
    openai_client.py      # OpenAI implementation
    together_client.py    # TogetherAI-compatible implementation
```

## API Endpoints

### `POST /flow`

Request:

```json
{
  "code": "def add(a, b):\n    return a + b"
}
```

Response:

```json
{
  "summary": "1. ...",
  "mermaid": "flowchart TD\nA[Start] --> B[Return result]"
}
```

### `POST /chat`

Request:

```json
{
  "code": "def add(a, b):\n    return a + b",
  "summary": "1. ...",
  "mermaid": "flowchart TD\n...",
  "messages": [
    { "role": "user", "content": "Why is this O(1)?" }
  ]
}
```

Response:

```json
{
  "content": "..."
}
```

## Backend Execution Flow

```mermaid
flowchart TD
  A[POST /flow] --> B[SummaryAgent]
  B --> C[LLM get_result]
  C --> D[FlowchartAgent]
  D --> E[LLM get_result]
  E --> F[Parse Mermaid JSON]
  F --> G[Normalize Mermaid]
  G --> H[Return summary and mermaid]
```

```mermaid
flowchart TD
  A[POST /chat] --> B[TutorChatAgent]
  B --> C[Build system prompt with code summary mermaid]
  C --> D[LLM get_result_with_history]
  D --> E[Return assistant content]
```

## Configuration

Environment variables:
- `OPENAI_API_KEY` (required)

Defaults:
- CORS origin: `http://localhost:3000`
- Model: `gpt-3.5-turbo`

## Run Locally

```bash
cd server
python3 -m pip install -r requirements.txt
export OPENAI_API_KEY="your-key"
uvicorn app:app --host 0.0.0.0 --port 8000
```

## Design Notes

- Prompts are centralized in `core/prompt_library.py` for easier tuning.
- Mermaid normalization is isolated to keep rendering consistent.
- LLM clients implement a shared interface for provider swap flexibility.
