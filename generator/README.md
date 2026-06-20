# Persona-Adaptive Customer Support Agent

An intelligent support agent that detects a customer's communication style and adapts its tone automatically — powered by **Google Gemini** and **ChromaDB**.

## Architecture

```
[User Message] ──> [Persona Classifier] ──> [Persona Tag: Tech/Frustrated/Exec]
                        │
                        ▼
                [Vector Database] ──> [Cosine Similarity Search] ──> [Top-K Chunks]
                        │
                        ▼
            [Adaptive Prompt Engine] ──> (Retrieval Quality Check)
                        │                                  │
                        │ (Sufficient Info Found)          │ (Low Confidence / Sensitive)
                        ▼                                  ▼
             [Generate Adaptive Response]         [Escalate to Human Agent]
                                                           │
                                                           ▼
                                                [Generate Handoff JSON]
```

## Project Structure

```
persona-support-agent/
├── data/
│   ├── api_troubleshooting.md
│   ├── billing_policy.txt
│   └── password_reset_guide.pdf   ← add your own PDF here
├── src/
│   ├── __init__.py
│   ├── config.py        ← thresholds & constants
│   ├── classifier.py    ← persona detection
│   ├── rag_pipeline.py  ← ingest, embed, retrieve
│   ├── generator.py     ← adaptive prompt + LLM call
│   └── escalator.py     ← escalation logic & handoff JSON
├── app.py               ← Streamlit UI
├── requirements.txt
├── .env                 ← API key (git-ignored)
└── README.md
```

## Setup

### 1. Clone & create a virtual environment

```bash
git clone <your-repo-url>
cd persona-support-agent
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add your Gemini API key

```bash
# .env
GEMINI_API_KEY="your_actual_gemini_api_key_here"
```

Get a free key at <https://aistudio.google.com/app/apikey>.

### 4. Add knowledge-base documents

Place `.txt`, `.md`, or `.pdf` support articles inside the `data/` folder.  
At least one PDF is required (e.g. a password-reset guide).

### 5. Run the app

```bash
streamlit run app.py
```

The app will index your documents on first launch and open at `http://localhost:8501`.

## Personas

| Persona                | Detection signals                              | Response style                                       |
| ---------------------- | ---------------------------------------------- | ---------------------------------------------------- |
| **Technical Expert**   | API jargon, code, config questions             | Root-cause analysis, code blocks, precise parameters |
| **Frustrated User**    | Emotional language, urgency, exclamation marks | Empathetic opening, simple bullet steps, no jargon   |
| **Business Executive** | ROI, timelines, business impact                | Ultra-brief, professional, outcome-focused           |

## Escalation Triggers

| Trigger                  | Threshold                        |
| ------------------------ | -------------------------------- |
| Low retrieval confidence | Cosine similarity < 0.45         |
| Sensitive topic          | billing, refund, legal, fraud, … |
| Persistent frustration   | 3+ consecutive frustrated turns  |

## Testing

Use the **Test Scenarios** panel in the sidebar to fire the five verification cases from the assignment spec.
