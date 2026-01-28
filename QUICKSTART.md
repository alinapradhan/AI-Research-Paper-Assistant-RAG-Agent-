# Quick Start Guide

This guide will help you get started with the AI Research Paper Assistant in minutes.

## Prerequisites

- Python 3.8 or higher
- pip package manager
- 4GB+ RAM (8GB+ recommended)

## Installation Steps

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: This may take 5-10 minutes as it downloads models and dependencies.

### 2. Verify Installation

```bash
python verify_setup.py
```

This script checks that all files are in place and syntax is correct.

## Basic Usage

### Option 1: Interactive Mode (Easiest)

1. Place your PDF research papers in the `./papers` directory:
```bash
mkdir -p papers
cp /path/to/your/papers/*.pdf papers/
```

2. Run the interactive example:
```bash
python example_usage.py
```

3. Select option 5 (Interactive mode) or just press Enter

4. Ask questions about your papers!

### Option 2: Python Script

Create a file called `my_assistant.py`:

```python
from rag_assistant import ResearchPaperAssistant

# Initialize
assistant = ResearchPaperAssistant()

# Upload papers (optional - can also copy directly to ./papers/)
assistant.upload_papers(['path/to/paper1.pdf', 'path/to/paper2.pdf'])

# Index papers
assistant.index_papers()

# Ask questions
answer = assistant.ask_question("What are the main contributions?")
print(answer)

# Compare papers
comparison = assistant.ask_question(
    "Compare the methodologies used",
    mode="comparison"
)
print(comparison)

# Get summary
summary = assistant.ask_question(
    "Summarize the key findings",
    mode="summary"
)
print(summary)
```

Run it:
```bash
python my_assistant.py
```

## Example Workflow

1. **Upload papers**: Place PDFs in `./papers` directory
2. **Index**: Run `assistant.index_papers()` once
3. **Query**: Ask multiple questions without re-indexing
4. **Add more**: Upload new papers and re-run indexing

## Common Questions

### Q: How do I use different models?

Edit `.env` file (copy from `.env.example`):
```bash
# For better quality (requires more RAM):
LLM_MODEL=google/flan-t5-large

# For faster embedding:
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Q: Can I use GPU?

Yes! If you have CUDA installed, the system will automatically use GPU.

### Q: How many papers can I index?

Depends on your RAM. Start with 5-10 papers, then scale up.

### Q: Do I need an API key?

No! Everything runs locally. No API keys required.

### Q: Can I clear the database?

Yes:
```python
assistant.clear_database()
```

## Troubleshooting

### Out of Memory Error

- Use a smaller model: `LLM_MODEL=google/flan-t5-small`
- Process fewer papers
- Reduce `similarity_top_k` parameter

### Slow Performance

- Use GPU if available
- Use lighter models
- Reduce document chunk size

### Poor Answers

- Use larger models: `LLM_MODEL=google/flan-t5-large`
- Increase `similarity_top_k` for more context
- Ensure papers are relevant to your question

## Advanced Features

### Custom Retrieval

```python
# Retrieve more context
answer = assistant.ask_question(
    "What are the limitations?",
    similarity_top_k=10
)
```

### Using LangChain Agent

```python
# Complex multi-step task
response = assistant.use_agent(
    "Compare results across papers and identify patterns"
)
```

### Agent Tools

```python
# Get available tools
tools = assistant.get_available_tools()
for tool in tools:
    print(f"{tool.name}: {tool.description}")
```

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Explore [example_usage.py](example_usage.py) for more examples
- Check out the code in individual modules for customization

## Support

For issues or questions:
- Check the troubleshooting section above
- Review the README.md
- Open an issue on GitHub

## Architecture Overview

```
User Question
    ↓
Query Engine
    ↓
Vector Search (ChromaDB)
    ↓
Retrieve Relevant Sections
    ↓
LLM (Hugging Face)
    ↓
Generated Answer
```

The system uses RAG (Retrieval-Augmented Generation) to:
1. Convert papers to embeddings
2. Store in vector database
3. Find relevant sections via similarity search
4. Generate answers using LLM with context

Happy researching! 🚀📚
