"""
Simple tests for the AI Research Paper Assistant.
These tests verify basic functionality without requiring actual PDF files.
"""
import unittest
from unittest.mock import Mock, patch, MagicMock
from pathlib import Path
import sys

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from document_loader import PaperLoader
from vector_db import VectorDBManager
from llm_manager import LLMManager
from agent_tools import AgentTools
from rag_assistant import ResearchPaperAssistant


class TestPaperLoader(unittest.TestCase):
    """Test PaperLoader class."""
    
    def test_initialization(self):
        """Test PaperLoader initializes correctly."""
        loader = PaperLoader("./test_papers")
        self.assertIsNotNone(loader)
        self.assertEqual(loader.papers_dir, Path("./test_papers"))
    
    def test_papers_dir_creation(self):
        """Test that papers directory is created."""
        import tempfile
        import shutil
        
        temp_dir = tempfile.mkdtemp()
        try:
            papers_path = Path(temp_dir) / "papers"
            loader = PaperLoader(str(papers_path))
            self.assertTrue(papers_path.exists())
        finally:
            shutil.rmtree(temp_dir)


class TestLLMManager(unittest.TestCase):
    """Test LLMManager class."""
    
    def test_prompt_templates(self):
        """Test that prompt templates are defined."""
        self.assertIsNotNone(LLMManager.QA_PROMPT_TEMPLATE)
        self.assertIsNotNone(LLMManager.COMPARISON_PROMPT_TEMPLATE)
        self.assertIsNotNone(LLMManager.SUMMARY_PROMPT_TEMPLATE)
        
        # Check templates contain required placeholders
        self.assertIn("{context_str}", LLMManager.QA_PROMPT_TEMPLATE)
        self.assertIn("{query_str}", LLMManager.QA_PROMPT_TEMPLATE)


class TestAgentTools(unittest.TestCase):
    """Test AgentTools class."""
    
    def test_initialization(self):
        """Test AgentTools initializes correctly."""
        mock_llm = Mock()
        mock_db = Mock()
        
        agent_tools = AgentTools(mock_llm, mock_db)
        self.assertIsNotNone(agent_tools)
        self.assertEqual(agent_tools.llm_manager, mock_llm)
        self.assertEqual(agent_tools.vector_db_manager, mock_db)
    
    def test_get_tools(self):
        """Test that agent tools are created."""
        mock_llm = Mock()
        mock_db = Mock()
        
        agent_tools = AgentTools(mock_llm, mock_db)
        tools = agent_tools.get_tools()
        
        self.assertEqual(len(tools), 3)
        tool_names = [tool.name for tool in tools]
        self.assertIn("Retrieve", tool_names)
        self.assertIn("Summarize", tool_names)
        self.assertIn("Compare", tool_names)


class TestResearchPaperAssistant(unittest.TestCase):
    """Test ResearchPaperAssistant class."""
    
    @patch('rag_assistant.LLMManager')
    @patch('rag_assistant.VectorDBManager')
    @patch('rag_assistant.PaperLoader')
    def test_initialization(self, mock_loader, mock_db, mock_llm):
        """Test ResearchPaperAssistant initializes correctly."""
        # Mock the components to avoid loading actual models
        mock_loader.return_value = Mock()
        mock_db.return_value = Mock()
        mock_llm.return_value = Mock()
        
        assistant = ResearchPaperAssistant()
        
        self.assertIsNotNone(assistant)
        self.assertFalse(assistant.indexed)
    
    @patch('rag_assistant.LLMManager')
    @patch('rag_assistant.VectorDBManager')
    @patch('rag_assistant.PaperLoader')
    def test_get_available_tools(self, mock_loader, mock_db, mock_llm):
        """Test getting available tools."""
        mock_loader.return_value = Mock()
        mock_db.return_value = Mock()
        mock_llm.return_value = Mock()
        
        assistant = ResearchPaperAssistant()
        tools = assistant.get_available_tools()
        
        self.assertEqual(len(tools), 3)


class TestIntegration(unittest.TestCase):
    """Integration tests for the system."""
    
    def test_workflow_structure(self):
        """Test that the workflow components are properly structured."""
        # This test verifies the system structure without loading models
        
        # Check that all necessary modules can be imported
        try:
            from document_loader import PaperLoader
            from vector_db import VectorDBManager
            from llm_manager import LLMManager
            from agent_tools import AgentTools
            from rag_assistant import ResearchPaperAssistant
            
            # Check that key classes have expected methods
            self.assertTrue(hasattr(PaperLoader, 'load_paper'))
            self.assertTrue(hasattr(PaperLoader, 'upload_paper'))
            self.assertTrue(hasattr(VectorDBManager, 'index_documents'))
            self.assertTrue(hasattr(LLMManager, 'create_query_engine'))
            self.assertTrue(hasattr(AgentTools, 'get_tools'))
            self.assertTrue(hasattr(ResearchPaperAssistant, 'ask_question'))
            
        except ImportError as e:
            self.fail(f"Failed to import modules: {e}")


def run_tests():
    """Run all tests."""
    print("=" * 60)
    print("Running Tests for AI Research Paper Assistant")
    print("=" * 60)
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test cases
    suite.addTests(loader.loadTestsFromTestCase(TestPaperLoader))
    suite.addTests(loader.loadTestsFromTestCase(TestLLMManager))
    suite.addTests(loader.loadTestsFromTestCase(TestAgentTools))
    suite.addTests(loader.loadTestsFromTestCase(TestResearchPaperAssistant))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("=" * 60)
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
