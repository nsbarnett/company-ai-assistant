# Company AI Assistant

A Retrieval-Augmented Generation (RAG) powered AI assistant designed to help employees quickly access and interact with company knowledge. The application combines document retrieval, semantic search, and OpenAI language models to provide accurate, context-aware responses based on internal company information.

## Features

* Retrieval-Augmented Generation (RAG) pipeline
* OpenAI-powered conversational interface
* FastAPI backend
* Document ingestion and retrieval
* Semantic search across company knowledge
* Dockerized deployment
* Environment-based configuration
* REST API endpoints for chat interactions
* Extensible architecture for future integrations

## Tech Stack

### Backend

* Python
* FastAPI
* Uvicorn

### AI & Retrieval

* OpenAI API
* Vector embeddings
* Retrieval-Augmented Generation (RAG)

### Infrastructure

* Docker
* Docker Compose (optional)

## Project Structure

```text
company-ai-assistant/
│
├── app/
│   ├── main.py
│   ├── routes/
│   ├── services/
│   ├── rag/
│   ├── models/
│   └── database/
│
├── data/
├── tests/
├── requirements.txt
├── Dockerfile
├── .env
└── README.md
```

## Installation

### Clone the Repository

```bash
git clone https://github.com/nsbarnett/company-ai-assistant.git
cd company-ai-assistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

Windows:

```powershell
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_api_key_here
```

Add any additional environment variables required by your deployment.

## Running Locally

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://localhost:8000
```

Interactive documentation:

```text
http://localhost:8000/docs
```

## Docker

### Build the Image

```bash
docker build -t company-ai-assistant .
```

### Run the Container

```bash
docker run -p 8000:8000 --env-file .env company-ai-assistant
```

## API Overview

### Chat Endpoint

```http
POST /chat
```

Example request:

```json
{
  "message": "What is our PTO policy?"
}
```

Example response:

```json
{
  "response": "According to the employee handbook..."
}
```

## Future Improvements

* User authentication and authorization
* Role-based access control
* Conversation history
* Source citations for retrieved documents
* Admin document management portal
* Slack and Microsoft Teams integrations
* Multi-model support
* Analytics and usage tracking

## Development Goals

The purpose of this project is to explore practical applications of Retrieval-Augmented Generation (RAG) by building a scalable AI assistant capable of answering questions from company-specific knowledge sources while reducing hallucinations and improving response accuracy.

## License

This project is intended for educational, research, and internal development purposes.
