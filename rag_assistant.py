"""
AI Research Paper Assistant with RAG (Retrieval-Augmented Generation).

This is the main application that orchestrates:
- Document loading and uploading
- Vector database indexing
- LLM-based question answering
- LangChain agent tools for retrieval, summarization, and comparison
"""
import os
from pathlib import Path
from typing import List, Optional

from dotenv import load_dotenv

from document_loader import PaperLoader
from vector_db import VectorDBManager
from llm_manager import LLMManager
from agent_tools import AgentTools


class ResearchPaperAssistant:
    """Main class for the AI Research Paper Assistant."""
    
    def __init__(
        self,
        papers_dir: str = "./papers",
        db_path: str = "./chroma_db",
        embedding_model: str = None,
        llm_model: str = None
    ):
        """
        Initialize the Research Paper Assistant.
        
        Args:
            papers_dir: Directory for storing uploaded papers
            db_path: Path for ChromaDB persistence
            embedding_model: HuggingFace embedding model name
            llm_model: HuggingFace LLM model name
        """
        # Load environment variables
        load_dotenv()
        
        # Get model names from env or use defaults
        self.embedding_model = embedding_model or os.getenv(
            "EMBEDDING_MODEL",
            "sentence-transformers/all-MiniLM-L6-v2"
        )
        self.llm_model = llm_model or os.getenv(
            "LLM_MODEL",
            "google/flan-t5-base"
        )
        
        # Initialize components
        print("=" * 60)
        print("Initializing AI Research Paper Assistant")
        print("=" * 60)
        
        self.paper_loader = PaperLoader(papers_dir)
        print(f"✓ Paper loader initialized (papers_dir: {papers_dir})")
        
        self.vector_db = VectorDBManager(
            db_path=db_path,
            embedding_model=self.embedding_model
        )
        print(f"✓ Vector database initialized (db_path: {db_path})")
        
        self.llm_manager = LLMManager(
            model_name=self.llm_model
        )
        print(f"✓ LLM manager initialized (model: {self.llm_model})")
        
        self.agent_tools = AgentTools(self.llm_manager, self.vector_db)
        print("✓ Agent tools initialized")
        
        self.indexed = False
        print("=" * 60)
    
    def upload_papers(self, paper_paths: List[str]) -> List[str]:
        """
        Upload research papers to the system.
        
        Args:
            paper_paths: List of paths to PDF files
            
        Returns:
            List of uploaded file paths
        """
        print("\n" + "=" * 60)
        print("Uploading Papers")
        print("=" * 60)
        
        uploaded_paths = []
        for paper_path in paper_paths:
            try:
                uploaded_path = self.paper_loader.upload_paper(paper_path)
                uploaded_paths.append(uploaded_path)
            except Exception as e:
                print(f"Error uploading {paper_path}: {e}")
        
        print(f"\n✓ Successfully uploaded {len(uploaded_paths)} papers")
        return uploaded_paths
    
    def index_papers(self, paper_paths: Optional[List[str]] = None):
        """
        Index papers into the vector database.
        
        Args:
            paper_paths: Optional list of specific paper paths to index.
                        If None, indexes all papers in papers_dir.
        """
        print("\n" + "=" * 60)
        print("Indexing Papers")
        print("=" * 60)
        
        # Load documents
        documents = self.paper_loader.load_papers(paper_paths)
        
        if not documents:
            print("No documents to index!")
            return
        
        # Index into vector database
        index = self.vector_db.index_documents(documents)
        
        # Set index for agent tools
        self.agent_tools.set_index(index)
        
        self.indexed = True
        print(f"\n✓ Successfully indexed {len(documents)} papers")
    
    def ask_question(
        self,
        question: str,
        mode: str = "qa",
        similarity_top_k: int = 5
    ) -> str:
        """
        Ask a question about the research papers.
        
        Args:
            question: Question to ask
            mode: Query mode - 'qa', 'comparison', or 'summary'
            similarity_top_k: Number of similar chunks to retrieve
            
        Returns:
            Answer string
        """
        if not self.indexed:
            return "No papers indexed yet. Please upload and index papers first."
        
        print("\n" + "=" * 60)
        print(f"Question ({mode} mode)")
        print("=" * 60)
        
        index = self.vector_db.get_index()
        query_engine = self.llm_manager.create_query_engine(
            index,
            similarity_top_k=similarity_top_k,
            mode=mode
        )
        
        response = self.llm_manager.query(query_engine, question)
        
        print("\n" + "-" * 60)
        print("Answer:")
        print("-" * 60)
        print(response)
        print("=" * 60)
        
        return response
    
    def use_agent(self, task: str) -> str:
        """
        Use LangChain agent to process a task.
        
        Args:
            task: Task description for the agent
            
        Returns:
            Agent response
        """
        if not self.indexed:
            return "No papers indexed yet. Please upload and index papers first."
        
        print("\n" + "=" * 60)
        print("Using LangChain Agent")
        print("=" * 60)
        
        agent = self.agent_tools.create_agent()
        response = agent.run(task)
        
        print("\n" + "-" * 60)
        print("Agent Response:")
        print("-" * 60)
        print(response)
        print("=" * 60)
        
        return response
    
    def clear_database(self):
        """Clear all indexed papers from the database."""
        self.vector_db.clear_database()
        self.indexed = False
        print("✓ Database cleared")
    
    def get_available_tools(self) -> List:
        """Get list of available agent tools."""
        return self.agent_tools.get_tools()


def main():
    """Example usage of the Research Paper Assistant."""
    # Initialize assistant
    assistant = ResearchPaperAssistant()
    
    print("\nAI Research Paper Assistant initialized!")
    print("\nAvailable operations:")
    print("1. Upload papers: assistant.upload_papers(['path/to/paper.pdf'])")
    print("2. Index papers: assistant.index_papers()")
    print("3. Ask questions: assistant.ask_question('What is the main contribution?')")
    print("4. Compare papers: assistant.ask_question('Compare methodologies', mode='comparison')")
    print("5. Summarize: assistant.ask_question('Summarize findings', mode='summary')")
    print("6. Use agent: assistant.use_agent('Compare the results across papers')")
    
    return assistant


if __name__ == "__main__":
    assistant = main()
