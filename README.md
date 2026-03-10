# AI Agent Platform 🤖

A comprehensive AI-powered platform featuring intelligent agents, RAG (Retrieval-Augmented Generation), SQL query interfaces, PDF document processing, and vision/voice capabilities built with LangChain.

## 🌟 Features

### Core Components

1. **Agent Orchestration** (`agent.py`)
   - Intelligent routing between database queries and general AI conversations
   - Automated SQL generation from natural language questions
   - Multi-step reasoning pipeline

2. **RAG Engine** (`lc_rag.py`)
   - Document chunking and vector embedding
   - FAISS-based semantic search
   - Context-aware question answering

3. **SQL Query Interface** (`lc_sql.py`)
   - Natural language to SQL conversion
   - Database schema understanding
   - Result interpretation and formatting

4. **PDF Document Processing** (`pdfreder.py`)
   - Layout-aware PDF text extraction
   - Smart content chunking
   - Semantic search within documents

5. **Vision & Voice Module** (`vv.py`)
   - FastAPI-based REST API
   - Real-time AI question answering
   - Production-ready endpoint

6. **LangChain Integration** (`langchin.py`)
   - Conversational memory management
   - Context-aware chat sessions
   - Multi-turn dialogue support

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- pip package manager
- Git

### Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd "بايتون مع ai"
```

2. **Install dependencies**
```bash
pip install python-dotenv requests psycopg2-binary langchain-openai langchain-community langchain-classic langchain-experimental pdfplumber numpy fastapi uvicorn sentence-transformers faiss-cpu
```

3. **Configure environment variables**
   
   Create a `.env` file in the project root with your API keys:

```env
# OpenRouter API Key
OPENROUTER_API_KEY=your_api_key_here

# Database Configuration
DB_HOST=aws-1-ap-southeast-2.pooler.supabase.com
DB_NAME=postgres
DB_USER=postgres.your_user_id
DB_PASSWORD=your_password
DB_PORT=6543

# PDF File Path
PDF_PATH=/path/to/your/document.pdf
```

⚠️ **Security Note**: The `.env` file is gitignored by default. Never commit sensitive credentials to version control!

## 📖 Usage Examples

### 1. AI Agent System
```bash
python agent.py
```

The agent will automatically decide whether to query the database or use general AI based on your question.

**Example Questions:**
- "كم موعد عندي هاد الأسبوع؟" (Database query)
- "شو هو الذكاء الاصطناعي؟" (General AI)

### 2. RAG Document Q&A
```bash
python lc_rag.py
```

Upload a PDF document and ask questions about its content using semantic search.

### 3. Natural Language SQL
```bash
python lc_sql.py
```

Ask questions in natural language and get SQL-based answers from your database.

**Example:**
```python
"كم عدد المواعيد في جدول المواعدات؟"
```

### 4. PDF Reader with AI
```bash
python pdfreder.py
```

Extract text from PDFs and get AI-powered answers based on the document content.

### 5. FastAPI Web Service
```bash
# Start the server
uvicorn vv:app --reload

# Test the endpoint
curl -X POST "http://localhost:8000/ask?question=What is AI?"
```

### 6. Conversational Chat
```bash
python langchin.py
```

Engage in multi-turn conversations with memory retention.

## 🏗️ Architecture

```
AI Agent Platform
├── Agent Orchestration Layer(Intelligent routing)
├── LangChain Core (LLM interactions)
├── Data Processing Layer
│   ├── PDF Processing (pdfplumber)
│   ├── Text Chunking (RecursiveCharacterTextSplitter)
│   └── Vector Storage (FAISS)
├── Query Interfaces
│   ├── SQL Database (PostgreSQL via Supabase)
│   └── Natural Language Processing
└── API Layer (FastAPI)
```

## 📁 Project Structure

```
.
├── .env                  # Environment variables (DO NOT COMMIT)
├── .gitignore           # Git ignore rules
├── config.py            # Configuration loader
├── agent.py             # Main agent orchestration
├── langchin.py          # LangChain chat with memory
├── lc_rag.py            # RAG implementation
├── lc_sql.py            # SQL query interface
├── pdfreder.py          # PDF document processor
├── vv.py                # FastAPI web service
└── README.md            # This file
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENROUTER_API_KEY` | Your OpenRouter API key | ✅ Yes |
| `DB_HOST` | Database host | ✅ Yes |
| `DB_NAME` | Database name | ✅ Yes |
| `DB_USER` | Database username | ✅ Yes |
| `DB_PASSWORD` | Database password | ✅ Yes |
| `DB_PORT` | Database port | ✅ Yes |
| `PDF_PATH` | Path to PDF document | ✅ Yes |

### Models Used

- **Step Functions**: `stepfun/step-3.5-flash:free`
- **Meta Llama**: `meta-llama/llama-3.3-70b-instruct:free`
- **Google Gemma**: `google/gemma-3-4b-it:free`

All models are accessed via OpenRouter API.

## 🛡️ Security Best Practices

✅ **Implemented:**
- Environment variable configuration (`.env`)
- Git ignore for sensitive files
- Centralized secrets management
- No hardcoded credentials

🔒 **Recommendations:**
- Use different API keys for development and production
- Rotate credentials regularly
- Enable database SSL/TLS connections
- Implement rate limiting for API endpoints
- Add authentication for web services

## 📦 Dependencies

Core packages:
```txt
python-dotenv>=1.0.0
requests>=2.31.0
psycopg2-binary>=2.9.9
langchain-openai>=0.0.5
langchain-community>=0.0.20
langchain-classic>=0.0.1
langchain-experimental>=0.0.50
pdfplumber>=0.10.3
numpy>=1.26.0
fastapi>=0.109.0
uvicorn>=0.27.0
sentence-transformers>=2.3.1
faiss-cpu>=1.7.4
```

## 🐛 Troubleshooting

### Common Issues

**1. ModuleNotFoundError**
```bash
pip install -r requirements.txt
```

**2. Database Connection Failed**
- Check your `.env` file credentials
- Verify network connectivity to Supabase
- Ensure SSL mode is set to "require"

**3. API Key Errors**
- Verify your OpenRouter API key is valid
- Check API key format in `.env`
- Ensure no extra spaces or quotes

**4. PDF Loading Issues**
- Verify the PDF path in `.env` is correct
- Check file permissions
- Ensure PDF is not corrupted

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the MIT License.

## 📧 Support

For issues, questions, or contributions, please open an issue on GitHub.

## 🎯 Roadmap

- [ ] Add authentication middleware
- [ ] Implement streaming responses
- [ ] Add support for multiple PDF formats
- [ ] Create web UI interface
- [ ] Add monitoring and logging
- [ ] Dockerize the application
- [ ] Add unit and integration tests
- [ ] Support additional database types

---

**Made with ❤️ by [yahya mosa]**

*Empowering intelligent applications with AI*
