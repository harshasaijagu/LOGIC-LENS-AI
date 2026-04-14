# LogicLens AI UI

The UI is a Vue 3 + Vite application focused on a minimal learning workflow:
- Enter Python code
- Generate flowchart + summary
- Ask follow-up questions in chat

## Folder Structure

```text
ui/
  index.html
  package.json
  vite.config.js
  src/
    main.js
    App.vue
    styles.css
    services/
      api.js
    components/
      AboutSection.vue
      CodePanel.vue
      FlowPanel.vue
      ChatPanel.vue
```

## UI Architecture

```mermaid
flowchart TD
  App[App.vue] --> About[AboutSection]
  App --> Code[CodePanel]
  App --> Flow[FlowPanel]
  App --> Chat[ChatPanel]
  App --> API[services/api.js]
  API --> Backend[FastAPI endpoints]
```

## Feature Map

- **Branding**: LogicLens AI title and learning-focused about section.
- **Code Panel**: Python input editor and `Generate Flow` action.
- **Flow Panel**: Mermaid diagram rendering + text summary display.
- **Chat Panel**: Contextual Q&A based on current code, summary, and flowchart.
- **Theme Toggle**: Light/Dark switch with persisted preference.

## Data Flow

```mermaid
flowchart LR
  User[User] --> CodePanel
  CodePanel -->|Generate Flow| APIFlow[POST /flow]
  APIFlow --> AppState[App state summary and mermaid]
  AppState --> FlowPanel
  User --> ChatPanel
  ChatPanel -->|Send| APIChat[POST /chat]
  APIChat --> AppState
  AppState --> ChatPanel
```

## Run Locally

```bash
cd ui
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000).

## Build

```bash
npm run build
```

## Backend Contract

The UI expects backend at `http://localhost:8000`:
- `POST /flow` -> `{ summary, mermaid }`
- `POST /chat` -> `{ content }`

Update `src/services/api.js` if backend URL changes.
