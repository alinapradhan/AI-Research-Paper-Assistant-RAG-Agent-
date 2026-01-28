"""
Verification script for AI Research Paper Assistant.
Checks code structure and dependencies without requiring full installation.
"""
import os
import sys
from pathlib import Path


def check_file_exists(filepath, description):
    """Check if a file exists."""
    if Path(filepath).exists():
        print(f"✓ {description}: {filepath}")
        return True
    else:
        print(f"✗ {description}: {filepath} NOT FOUND")
        return False


def check_python_syntax(filepath):
    """Check if Python file has valid syntax."""
    try:
        with open(filepath, 'r') as f:
            code = f.read()
        compile(code, filepath, 'exec')
        return True
    except SyntaxError as e:
        print(f"  ✗ Syntax error in {filepath}: {e}")
        return False


def check_imports_in_file(filepath, expected_imports):
    """Check if file contains expected imports."""
    with open(filepath, 'r') as f:
        content = f.read()
    
    missing = []
    for imp in expected_imports:
        if imp not in content:
            missing.append(imp)
    
    if missing:
        print(f"  ! Missing imports in {filepath}: {missing}")
    return len(missing) == 0


def main():
    """Run verification checks."""
    print("=" * 80)
    print("AI Research Paper Assistant - Verification")
    print("=" * 80)
    
    base_dir = Path("/home/runner/work/AI-Research-Paper-Assistant-RAG-Agent-/AI-Research-Paper-Assistant-RAG-Agent-")
    os.chdir(base_dir)
    
    all_checks_passed = True
    
    # Check project structure
    print("\n1. Checking project structure...")
    print("-" * 80)
    
    required_files = [
        ("requirements.txt", "Dependencies file"),
        (".gitignore", "Git ignore file"),
        (".env.example", "Environment config template"),
        ("README.md", "Documentation"),
        ("document_loader.py", "Document loader module"),
        ("vector_db.py", "Vector database module"),
        ("llm_manager.py", "LLM manager module"),
        ("agent_tools.py", "Agent tools module"),
        ("rag_assistant.py", "Main application"),
        ("example_usage.py", "Example usage script"),
        ("test_rag_assistant.py", "Test suite"),
    ]
    
    for filepath, description in required_files:
        if not check_file_exists(filepath, description):
            all_checks_passed = False
    
    # Check Python syntax
    print("\n2. Checking Python syntax...")
    print("-" * 80)
    
    python_files = [
        "document_loader.py",
        "vector_db.py",
        "llm_manager.py",
        "agent_tools.py",
        "rag_assistant.py",
        "example_usage.py",
        "test_rag_assistant.py"
    ]
    
    for filepath in python_files:
        if Path(filepath).exists():
            if check_python_syntax(filepath):
                print(f"✓ Valid syntax: {filepath}")
            else:
                all_checks_passed = False
    
    # Check key dependencies
    print("\n3. Checking dependencies in requirements.txt...")
    print("-" * 80)
    
    with open("requirements.txt", 'r') as f:
        requirements = f.read()
    
    required_packages = [
        "llama-index",
        "langchain",
        "chromadb",
        "transformers",
        "pypdf",
        "sentence-transformers"
    ]
    
    for package in required_packages:
        if package in requirements:
            print(f"✓ Dependency found: {package}")
        else:
            print(f"✗ Missing dependency: {package}")
            all_checks_passed = False
    
    # Check module structure
    print("\n4. Checking module structure...")
    print("-" * 80)
    
    # Check document_loader.py
    if check_imports_in_file("document_loader.py", ["llama_index", "pypdf", "PdfReader"]):
        print("✓ document_loader.py has correct imports")
    
    # Check vector_db.py
    if check_imports_in_file("vector_db.py", ["llama_index", "chromadb", "VectorStoreIndex"]):
        print("✓ vector_db.py has correct imports")
    
    # Check llm_manager.py
    if check_imports_in_file("llm_manager.py", ["llama_index", "HuggingFaceLLM", "PromptTemplate"]):
        print("✓ llm_manager.py has correct imports")
    
    # Check agent_tools.py
    if check_imports_in_file("agent_tools.py", ["langchain", "Tool", "initialize_agent"]):
        print("✓ agent_tools.py has correct imports")
    
    # Check rag_assistant.py
    if check_imports_in_file("rag_assistant.py", ["document_loader", "vector_db", "llm_manager", "agent_tools"]):
        print("✓ rag_assistant.py has correct imports")
    
    # Check key classes exist
    print("\n5. Checking key classes and functions...")
    print("-" * 80)
    
    checks = [
        ("document_loader.py", ["class PaperLoader", "def load_paper", "def upload_paper"]),
        ("vector_db.py", ["class VectorDBManager", "def index_documents", "def get_index"]),
        ("llm_manager.py", ["class LLMManager", "def create_query_engine", "def query"]),
        ("agent_tools.py", ["class AgentTools", "def get_tools", "def create_agent"]),
        ("rag_assistant.py", ["class ResearchPaperAssistant", "def upload_papers", "def index_papers", "def ask_question", "def use_agent"]),
    ]
    
    for filepath, expected_items in checks:
        with open(filepath, 'r') as f:
            content = f.read()
        
        missing = []
        for item in expected_items:
            if item not in content:
                missing.append(item)
        
        if missing:
            print(f"✗ Missing in {filepath}: {missing}")
            all_checks_passed = False
        else:
            print(f"✓ {filepath} has all required items")
    
    # Check README documentation
    print("\n6. Checking README documentation...")
    print("-" * 80)
    
    with open("README.md", 'r') as f:
        readme = f.read()
    
    readme_sections = [
        "Features",
        "Tech Stack",
        "Installation",
        "Usage",
        "Project Structure",
        "Configuration"
    ]
    
    for section in readme_sections:
        if section in readme:
            print(f"✓ README section found: {section}")
        else:
            print(f"! README section may be missing: {section}")
    
    # Summary
    print("\n" + "=" * 80)
    print("Verification Summary")
    print("=" * 80)
    
    if all_checks_passed:
        print("✓ All critical checks passed!")
        print("\nThe AI Research Paper Assistant is properly structured.")
        print("\nNext steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Add PDF papers to ./papers directory")
        print("3. Run: python example_usage.py")
    else:
        print("✗ Some checks failed. Please review the output above.")
    
    print("=" * 80)
    
    return all_checks_passed


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
