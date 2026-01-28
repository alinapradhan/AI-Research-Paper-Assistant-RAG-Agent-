"""
Vector database setup using ChromaDB with LlamaIndex.
Handles document indexing and vector storage.
"""
import os
from typing import List, Optional
from pathlib import Path

from llama_index.core import (
    VectorStoreIndex,
    Document,
    StorageContext,
    Settings
)
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
import chromadb


class VectorDBManager:
    """Manages vector database operations for research papers."""
    
    def __init__(
        self,
        db_path: str = "./chroma_db",
        embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2",
        collection_name: str = "research_papers"
    ):
        """
        Initialize the vector database manager.
        
        Args:
            db_path: Path to ChromaDB persistence directory
            embedding_model: Name of the HuggingFace embedding model
            collection_name: Name of the ChromaDB collection
            
        Note:
            This class modifies global LlamaIndex Settings for embedding model,
            chunk size, and chunk overlap. If multiple instances with different
            configurations are needed, consider using separate processes or 
            managing settings manually.
        """
        self.db_path = Path(db_path)
        self.db_path.mkdir(exist_ok=True)
        self.collection_name = collection_name
        
        # Initialize embedding model
        print(f"Loading embedding model: {embedding_model}")
        self.embed_model = HuggingFaceEmbedding(
            model_name=embedding_model
        )
        
        # Set global embedding model
        Settings.embed_model = self.embed_model
        Settings.chunk_size = 512
        Settings.chunk_overlap = 50
        
        # Initialize ChromaDB client
        self.chroma_client = chromadb.PersistentClient(path=str(self.db_path))
        
        # Get or create collection
        self.chroma_collection = self.chroma_client.get_or_create_collection(
            name=self.collection_name
        )
        
        # Create vector store
        self.vector_store = ChromaVectorStore(
            chroma_collection=self.chroma_collection
        )
        
        self.index: Optional[VectorStoreIndex] = None
    
    def index_documents(self, documents: List[Document]) -> VectorStoreIndex:
        """
        Index documents into the vector database.
        
        Args:
            documents: List of Document objects to index
            
        Returns:
            VectorStoreIndex for querying
            
        Raises:
            ValueError: If documents list is empty
        """
        if not documents:
            raise ValueError("Cannot index empty document list. Please provide at least one document.")
        
        print(f"Indexing {len(documents)} documents...")
        
        # Create storage context
        storage_context = StorageContext.from_defaults(
            vector_store=self.vector_store
        )
        
        # Create or update index
        self.index = VectorStoreIndex.from_documents(
            documents,
            storage_context=storage_context,
            show_progress=True
        )
        
        print("Indexing complete!")
        return self.index
    
    def get_index(self) -> VectorStoreIndex:
        """
        Get the existing index.
        
        Returns:
            VectorStoreIndex for querying
        """
        if self.index is None:
            # Load existing index from vector store
            storage_context = StorageContext.from_defaults(
                vector_store=self.vector_store
            )
            self.index = VectorStoreIndex.from_vector_store(
                self.vector_store,
                storage_context=storage_context
            )
        
        return self.index
    
    def clear_database(self):
        """Clear all documents from the vector database."""
        self.chroma_client.delete_collection(name=self.collection_name)
        self.chroma_collection = self.chroma_client.get_or_create_collection(
            name=self.collection_name
        )
        self.vector_store = ChromaVectorStore(
            chroma_collection=self.chroma_collection
        )
        self.index = None
        print("Database cleared!")
