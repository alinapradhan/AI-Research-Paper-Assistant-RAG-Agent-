# AI Research Paper Assistant with RAG

An intelligent research paper assistant powered by Retrieval-Augmented Generation (RAG) technology. Upload multiple research papers, ask questions, and get AI-powered answers with relevant context extraction.

## 🚀 Features

- **📄 PDF Upload**: Upload multiple research papers in PDF format
- **🔍 Smart Retrieval**: Vector-based semantic search to find relevant sections
- **🤖 AI-Powered Q&A**: Ask questions and get answers based on paper content
- **📊 Comparison**: Compare methodologies, results, and findings across papers
- **📝 Summarization**: Generate concise summaries of key points
- **🛠️ Agent Tools**: LangChain agent for complex multi-step tasks

## 🏗️ Tech Stack

- **LlamaIndex**: Document indexing and query engine
- **ChromaDB**: Vector database for embeddings storage
- **Hugging Face**: Transformers and embedding models
- **LangChain**: Agent framework and tools
- **PyPDF**: PDF text extraction

## 📋 Requirements

- Python 3.8+
- 4GB+ RAM (8GB+ recommended for larger models)

## 🔧 Installation

1. Clone the repository:
```bash
git clone https://github.com/alinapradhan/AI-Research-Paper-Assistant-RAG-Agent-.git
cd AI-Research-Paper-Assistant-RAG-Agent-
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create environment configuration (optional):
```bash
cp .env.example .env
# Edit .env to customize model settings
```

## 💻 Usage

### Basic Usage

```python
from rag_assistant import ResearchPaperAssistant

# Initialize the assistant
assistant = ResearchPaperAssistant()

# Upload papers
assistant.upload_papers(['paper1.pdf', 'paper2.pdf'])

# Index papers into vector database
assistant.index_papers()

# Ask questions
response = assistant.ask_question("What are the main contributions?")
print(response)
```

### Comparison Mode

```python
# Compare across papers
response = assistant.ask_question(
    "Compare the methodologies used",
    mode="comparison"
)
```

### Summary Mode

```python
# Get summaries
response = assistant.ask_question(
    "Summarize the key findings",
    mode="summary"
)
```

### Using LangChain Agent

```python
# Use agent for complex tasks
response = assistant.use_agent(
    "Compare results and identify common patterns across papers"
)
```

### Interactive Mode

Run the example script for interactive usage:

```bash
python example_usage.py
```

## 📁 Project Structure

```
.
├── rag_assistant.py      # Main application class
├── document_loader.py    # PDF loading and processing
├── vector_db.py          # Vector database management
├── llm_manager.py        # LLM and query engine setup
├── agent_tools.py        # LangChain agent tools
├── example_usage.py      # Usage examples
├── requirements.txt      # Python dependencies
├── .env.example          # Environment configuration template
└── README.md            # This file
```

## 🔄 Workflow

1. **Upload Papers**: Place PDF files in the system
2. **Index Documents**: Extract text and create vector embeddings
3. **Store in Vector DB**: Save embeddings to ChromaDB for fast retrieval
4. **Ask Questions**: Query the system using natural language
5. **Retrieve Context**: Vector similarity search finds relevant sections
6. **Generate Answer**: LLM synthesizes answer from retrieved context

## ⚙️ Configuration

Edit `.env` file to customize:

```bash
# Embedding model for vector search
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2

# LLM for answer generation
LLM_MODEL=google/flan-t5-base

# Storage paths
CHROMA_DB_PATH=./chroma_db
PAPERS_DIR=./papers
```

### Alternative Models

You can use different Hugging Face models:

**Embedding Models:**
- `sentence-transformers/all-MiniLM-L6-v2` (default, fast)
- `sentence-transformers/all-mpnet-base-v2` (better quality)
- `BAAI/bge-small-en-v1.5` (balanced)

**LLM Models:**
- `google/flan-t5-base` (default, 250M params)
- `google/flan-t5-large` (780M params, better quality)
- `mistralai/Mistral-7B-Instruct-v0.1` (7B params, requires GPU)

## 🎯 Example Use Cases

1. **Literature Review**: Quickly find relevant information across multiple papers
2. **Methodology Comparison**: Compare approaches used in different studies
3. **Results Analysis**: Extract and compare experimental results
4. **Citation Finding**: Locate specific claims or findings
5. **Paper Summarization**: Get quick overviews of lengthy papers

## 🚀 Advanced Features

### Custom Retrieval Parameters

```python
# Retrieve more context chunks
response = assistant.ask_question(
    "What are the limitations?",
    similarity_top_k=10  # Retrieve top 10 similar chunks
)
```

### Available Agent Tools

```python
# Get list of available tools
tools = assistant.get_available_tools()
for tool in tools:
    print(f"{tool.name}: {tool.description}")
```

### Clear Database

```python
# Clear all indexed papers
assistant.clear_database()
```

## 🔒 Privacy & Security

- All processing happens locally on your machine
- No data is sent to external services (except model downloads)
- Papers are stored locally in `./papers` directory
- Vector database is stored locally in `./chroma_db` directory

## 🐛 Troubleshooting

**Issue: Out of memory errors**
- Use smaller models (e.g., `google/flan-t5-small`)
- Reduce `similarity_top_k` parameter
- Process fewer papers at once

**Issue: Slow performance**
- Use a GPU if available (set `device="cuda"`)
- Use lighter embedding models
- Reduce document chunk size

**Issue: Poor answer quality**
- Use larger LLM models
- Increase `similarity_top_k` for more context
- Ensure papers are properly indexed

## 📚 API Reference

### ResearchPaperAssistant

Main class for the assistant.

**Methods:**
- `upload_papers(paper_paths: List[str])`: Upload PDF papers
- `index_papers(paper_paths: Optional[List[str]])`: Index papers into vector DB
- `ask_question(question: str, mode: str, similarity_top_k: int)`: Query papers
- `use_agent(task: str)`: Use LangChain agent
- `clear_database()`: Clear all indexed papers
- `get_available_tools()`: Get agent tools list

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- LlamaIndex for the RAG framework
- Hugging Face for models and transformers
- ChromaDB for vector storage
- LangChain for agent tools

## 📧 Contact

For questions or feedback, please open an issue on GitHub.
