"""
LLM setup using Hugging Face models.
Handles query processing and response generation.
"""
from typing import Optional

from llama_index.core import Settings, PromptTemplate
from llama_index.llms.huggingface import HuggingFaceLLM
from llama_index.core.query_engine import RetrieverQueryEngine
from llama_index.core.retrievers import VectorIndexRetriever


class LLMManager:
    """Manages LLM operations for question answering."""
    
    # Default QA prompt template
    QA_PROMPT_TEMPLATE = """Context information from research papers is below.
---------------------
{context_str}
---------------------
Given the context information and not prior knowledge, answer the query.
If the context doesn't contain relevant information, say "I cannot find relevant information in the provided papers."

Query: {query_str}
Answer: """
    
    # Comparison prompt template
    COMPARISON_PROMPT_TEMPLATE = """Context information from multiple research papers is below.
---------------------
{context_str}
---------------------
Compare and contrast the information from different papers related to the query.
Highlight similarities and differences between the papers.

Query: {query_str}
Comparison: """
    
    # Summary prompt template
    SUMMARY_PROMPT_TEMPLATE = """Context information from research papers is below.
---------------------
{context_str}
---------------------
Provide a concise summary of the main points from the papers relevant to the query.

Query: {query_str}
Summary: """
    
    def __init__(
        self,
        model_name: str = "google/flan-t5-base",
        device: str = "cpu"
    ):
        """
        Initialize the LLM manager.
        
        Args:
            model_name: Name of the HuggingFace model
            device: Device to run the model on ('cpu' or 'cuda')
        """
        print(f"Loading LLM model: {model_name}")
        
        # Initialize HuggingFace LLM
        self.llm = HuggingFaceLLM(
            model_name=model_name,
            tokenizer_name=model_name,
            device_map=device,
            max_new_tokens=512,
            generate_kwargs={
                "temperature": 0.7,
                "do_sample": True,
                "top_p": 0.95
            }
        )
        
        # Set global LLM
        Settings.llm = self.llm
        
        print("LLM loaded successfully!")
    
    def create_query_engine(
        self,
        index,
        similarity_top_k: int = 5,
        mode: str = "qa"
    ):
        """
        Create a query engine for the indexed documents.
        
        Args:
            index: VectorStoreIndex to query
            similarity_top_k: Number of similar chunks to retrieve
            mode: Query mode - 'qa', 'comparison', or 'summary'
            
        Returns:
            Query engine for asking questions
        """
        # Select prompt template based on mode
        if mode == "comparison":
            prompt_text = self.COMPARISON_PROMPT_TEMPLATE
        elif mode == "summary":
            prompt_text = self.SUMMARY_PROMPT_TEMPLATE
        else:
            prompt_text = self.QA_PROMPT_TEMPLATE
        
        # Create custom prompt template
        qa_prompt = PromptTemplate(prompt_text)
        
        # Create retriever
        retriever = VectorIndexRetriever(
            index=index,
            similarity_top_k=similarity_top_k
        )
        
        # Create query engine with custom prompt
        query_engine = index.as_query_engine(
            similarity_top_k=similarity_top_k,
            text_qa_template=qa_prompt
        )
        
        return query_engine
    
    def query(
        self,
        query_engine,
        question: str
    ) -> str:
        """
        Query the indexed documents.
        
        Args:
            query_engine: Query engine to use
            question: Question to ask
            
        Returns:
            Answer string
        """
        print(f"\nQuery: {question}")
        print("Retrieving relevant information...")
        
        response = query_engine.query(question)
        
        return str(response)
