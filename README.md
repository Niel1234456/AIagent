# AI-Powered Customer Support Agent

This project is a production-ready, Transformer-based customer support agent. It uses Hugging Face models for Natural Language Understanding (NLU), a custom dispatcher for specialized domain logic, and a PII protection layer for compliance.

## Features
- **Transformer NLP**: Uses `distilbart` for zero-shot intent classification (no training data required).
- **Semantic FAQ**: Uses `paraphrase-TinyBERT-L6-v2` for high-accuracy semantic similarity searches.
- **Dynamic Knowledge Base**: Add custom text or upload documents (PDF/TXT) to enhance the chatbot's knowledge.
- **Dispatcher System**: Routes queries to specialized handlers for Account, Billing, Security, and Privacy.
- **Auto-Escalation**: Automatically flags low-confidence queries for human intervention.
- **PII Redaction**: Automatically detects and redacts emails, credit cards, SSNs, and phone numbers.
- **FastAPI Core**: High-performance asynchronous API.

## Prerequisites
- Python 3.9+
- 4GB+ RAM (distilbert model requires some memory)
- (Optional) CUDA-enabled GPU for faster inference

## Installation

1. Clone or download the project structure.
2. Install dependencies:
    pip install -r requirements.txt

## How to Run

1. Start the server:
    C:/Python312/python.exe -m src.main

2. The API will be available at `http://localhost:8000`.

   - Chat UI: `http://localhost:8000/`
   - Interactive API documentation: `http://localhost:8000/docs`
   - Health check: `http://localhost:8000/health`

## Usage Examples

You can interact with the chatbot via the web UI at `http://localhost:8000/` or by sending POST requests to the API endpoint `http://localhost:8000/chat`.

### Adding Context
- **Add Q&A Pair**: POST to `http://localhost:8000/add_text` with `{"question": "Your question", "answer": "Your answer"}`
- **Upload Document**: POST to `http://localhost:8000/upload_document` with a file (PDF or TXT, max 5MB)

### 1. Account Support
Send a POST request to `http://localhost:8000/chat`:
{
    "user_id": "user123",
    "query": "I'm locked out and need to reset my password."
}

### 2. PII Redaction Demo
{
    "user_id": "user123",
    "query": "My email is test@example.com and I need to delete my data."
}
*The system will internally redact the email and route to the Privacy Handler.*

### 3. Escalation Demo
{
    "user_id": "user123",
    "query": "The weather is nice today, what do you think about purple widgets?"
}
*The low confidence score will trigger an escalation response.*

### 4. Trying the Chatbot

To try the chatbot, send a POST request using curl:

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": "user123", "query": "Hello, I need help with my account."}'
```

## Project Structure
- `src/main.py`: API entry point and orchestration logic.
- `src/nlu_engine.py`: Transformer models for intent and FAQ retrieval.
- `src/dispatcher.py`: Routing core.
- `src/pii_protector.py`: Regex-based data redaction logic.
- `src/handlers/`: Domain-specific business logic for different support categories.

## Troubleshooting
- **Model Download**: On the first run, the system will download approximately 500MB of model weights from Hugging Face. Ensure you have an internet connection.
- **Memory Issues**: If you run out of RAM, ensure no other heavy processes are running, or switch the model in `nlu_engine.py` to a smaller version like `all-MiniLM-L6-v2`.
