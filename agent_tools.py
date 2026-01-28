"""
LangChain agent tools for the Research Paper Assistant.
Provides tools for document retrieval, summarization, and comparison.
"""
from typing import List, Optional

from langchain.tools import Tool
from langchain.agents import AgentType, initialize_agent
from langchain_community.llms import HuggingFacePipeline


class AgentTools:
    """LangChain agent tools for research paper operations."""
    
    def __init__(self, llm_manager, vector_db_manager):
        """
        Initialize agent tools.
        
        Args:
            llm_manager: LLMManager instance
            vector_db_manager: VectorDBManager instance
        """
        self.llm_manager = llm_manager
        self.vector_db_manager = vector_db_manager
        self.index = None
    
    def set_index(self, index):
        """Set the vector index for querying."""
        self.index = index
    
    def _retrieve_tool(self, query: str) -> str:
        """
        Retrieve relevant sections from research papers.
        
        Args:
            query: Search query
            
        Returns:
            Retrieved text sections
        """
        if self.index is None:
            return "No documents indexed yet. Please upload papers first."
        
        query_engine = self.llm_manager.create_query_engine(
            self.index,
            similarity_top_k=3,
            mode="qa"
        )
        
        response = self.llm_manager.query(query_engine, query)
        return response
    
    def _summarize_tool(self, query: str) -> str:
        """
        Summarize relevant sections from research papers.
        
        Args:
            query: Topic to summarize
            
        Returns:
            Summary text
        """
        if self.index is None:
            return "No documents indexed yet. Please upload papers first."
        
        query_engine = self.llm_manager.create_query_engine(
            self.index,
            similarity_top_k=5,
            mode="summary"
        )
        
        response = self.llm_manager.query(query_engine, query)
        return response
    
    def _compare_tool(self, query: str) -> str:
        """
        Compare information across multiple research papers.
        
        Args:
            query: Topic to compare
            
        Returns:
            Comparison text
        """
        if self.index is None:
            return "No documents indexed yet. Please upload papers first."
        
        query_engine = self.llm_manager.create_query_engine(
            self.index,
            similarity_top_k=7,
            mode="comparison"
        )
        
        response = self.llm_manager.query(query_engine, query)
        return response
    
    def get_tools(self) -> List[Tool]:
        """
        Get list of LangChain tools.
        
        Returns:
            List of Tool objects
        """
        tools = [
            Tool(
                name="Retrieve",
                func=self._retrieve_tool,
                description="Retrieve relevant sections from research papers based on a query. "
                           "Use this when you need to find specific information in the papers."
            ),
            Tool(
                name="Summarize",
                func=self._summarize_tool,
                description="Summarize information from research papers on a specific topic. "
                           "Use this when you need a concise overview of a topic across papers."
            ),
            Tool(
                name="Compare",
                func=self._compare_tool,
                description="Compare information across multiple research papers. "
                           "Use this when you need to identify similarities and differences between papers."
            )
        ]
        
        return tools
    
    def create_agent(self, llm=None):
        """
        Create a LangChain agent with the tools.
        
        Args:
            llm: Optional LangChain LLM to use. If None, uses HuggingFace pipeline.
            
        Returns:
            Initialized agent
        """
        if llm is None:
            # Create LangChain-compatible LLM from HuggingFace
            from transformers import pipeline
            hf_pipeline = pipeline(
                "text2text-generation",
                model="google/flan-t5-base",
                max_length=512
            )
            llm = HuggingFacePipeline(pipeline=hf_pipeline)
        
        tools = self.get_tools()
        
        agent = initialize_agent(
            tools=tools,
            llm=llm,
            agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            verbose=True,
            max_iterations=3,
            handle_parsing_errors=True
        )
        
        return agent
