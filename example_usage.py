"""
Example usage script for the AI Research Paper Assistant.

This script demonstrates how to:
1. Upload research papers
2. Index them into the vector database
3. Ask questions about the papers
4. Compare and summarize information
5. Use LangChain agent tools
"""
import os
import sys
from pathlib import Path

from rag_assistant import ResearchPaperAssistant


def example_basic_usage():
    """Basic usage example."""
    print("\n" + "=" * 80)
    print("EXAMPLE 1: Basic Usage")
    print("=" * 80)
    
    # Initialize the assistant
    assistant = ResearchPaperAssistant()
    
    # Note: For this example to work, you need to have PDF files
    # Place your research papers in a directory and update the paths below
    
    example_papers_dir = Path("./example_papers")
    
    if not example_papers_dir.exists():
        print("\nTo use this example:")
        print(f"1. Create directory: {example_papers_dir}")
        print("2. Add some research paper PDFs to that directory")
        print("3. Run this script again")
        return None
    
    # Find PDF files in example directory
    pdf_files = list(example_papers_dir.glob("*.pdf"))
    
    if not pdf_files:
        print(f"\nNo PDF files found in {example_papers_dir}")
        print("Please add some research paper PDFs and try again.")
        return None
    
    # Upload papers
    uploaded_paths = assistant.upload_papers([str(p) for p in pdf_files])
    
    # Index papers into vector database
    assistant.index_papers()
    
    # Ask a question
    response = assistant.ask_question(
        "What are the main contributions of these papers?"
    )
    
    return assistant


def example_comparison():
    """Example of comparing papers."""
    print("\n" + "=" * 80)
    print("EXAMPLE 2: Comparing Papers")
    print("=" * 80)
    
    assistant = ResearchPaperAssistant()
    
    # Assuming papers are already uploaded
    papers_dir = Path("./papers")
    if not list(papers_dir.glob("*.pdf")):
        print("No papers found. Please run example_basic_usage() first.")
        return None
    
    # Index existing papers
    assistant.index_papers()
    
    # Compare methodologies across papers
    response = assistant.ask_question(
        "Compare the methodologies used in different papers",
        mode="comparison"
    )
    
    return assistant


def example_summarization():
    """Example of summarizing papers."""
    print("\n" + "=" * 80)
    print("EXAMPLE 3: Summarizing Papers")
    print("=" * 80)
    
    assistant = ResearchPaperAssistant()
    
    # Assuming papers are already uploaded
    papers_dir = Path("./papers")
    if not list(papers_dir.glob("*.pdf")):
        print("No papers found. Please run example_basic_usage() first.")
        return None
    
    # Index existing papers
    assistant.index_papers()
    
    # Get summary of key findings
    response = assistant.ask_question(
        "Summarize the key findings and results",
        mode="summary"
    )
    
    return assistant


def example_agent_usage():
    """Example of using LangChain agent."""
    print("\n" + "=" * 80)
    print("EXAMPLE 4: Using LangChain Agent")
    print("=" * 80)
    
    assistant = ResearchPaperAssistant()
    
    # Assuming papers are already uploaded
    papers_dir = Path("./papers")
    if not list(papers_dir.glob("*.pdf")):
        print("No papers found. Please run example_basic_usage() first.")
        return None
    
    # Index existing papers
    assistant.index_papers()
    
    # Use agent to perform complex task
    response = assistant.use_agent(
        "Compare the experimental results across different papers and summarize the key differences"
    )
    
    return assistant


def interactive_mode():
    """Interactive mode for asking questions."""
    print("\n" + "=" * 80)
    print("INTERACTIVE MODE")
    print("=" * 80)
    
    assistant = ResearchPaperAssistant()
    
    # Check if papers exist
    papers_dir = Path("./papers")
    pdf_files = list(papers_dir.glob("*.pdf"))
    
    if not pdf_files:
        print("\nNo papers found in ./papers directory")
        print("Please add PDF files to ./papers and try again")
        return
    
    print(f"\nFound {len(pdf_files)} papers:")
    for pdf in pdf_files:
        print(f"  - {pdf.name}")
    
    # Index papers
    assistant.index_papers()
    
    print("\n" + "=" * 80)
    print("You can now ask questions about the papers!")
    print("Available modes: qa, comparison, summary")
    print("Type 'quit' to exit")
    print("=" * 80)
    
    while True:
        print("\n" + "-" * 80)
        question = input("Your question: ").strip()
        
        if question.lower() in ['quit', 'exit', 'q']:
            print("\nGoodbye!")
            break
        
        if not question:
            continue
        
        mode = input("Mode (qa/comparison/summary) [qa]: ").strip() or "qa"
        
        try:
            assistant.ask_question(question, mode=mode)
        except Exception as e:
            print(f"\nError: {e}")


def main():
    """Main function to run examples."""
    print("\n" + "=" * 80)
    print("AI Research Paper Assistant - Example Usage")
    print("=" * 80)
    
    print("\nAvailable examples:")
    print("1. Basic usage (upload and query)")
    print("2. Compare papers")
    print("3. Summarize papers")
    print("4. Use LangChain agent")
    print("5. Interactive mode")
    
    if len(sys.argv) > 1:
        choice = sys.argv[1]
    else:
        choice = input("\nSelect example (1-5) or press Enter for interactive mode: ").strip()
    
    if choice == "1":
        example_basic_usage()
    elif choice == "2":
        example_comparison()
    elif choice == "3":
        example_summarization()
    elif choice == "4":
        example_agent_usage()
    else:
        interactive_mode()


if __name__ == "__main__":
    main()
