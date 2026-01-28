"""
Document loader for research papers.
Handles PDF processing and text extraction.
"""
import os
from typing import List
from pathlib import Path

from llama_index.core import Document
from pypdf import PdfReader


class PaperLoader:
    """Loads research papers from PDF files."""
    
    def __init__(self, papers_dir: str = "./papers"):
        """
        Initialize the paper loader.
        
        Args:
            papers_dir: Directory containing PDF papers
        """
        self.papers_dir = Path(papers_dir)
        self.papers_dir.mkdir(exist_ok=True)
    
    def load_paper(self, pdf_path: str) -> Document:
        """
        Load a single PDF paper.
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            Document object with paper content
        """
        pdf_path = Path(pdf_path)
        
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF file not found: {pdf_path}")
        
        # Extract text from PDF
        reader = PdfReader(str(pdf_path))
        text = ""
        
        for page in reader.pages:
            text += page.extract_text() + "\n"
        
        # Validate extracted text
        if not text.strip():
            raise ValueError(f"No text could be extracted from PDF: {pdf_path}. "
                           "The file may be an image-only PDF or corrupted.")
        
        # Create document with metadata
        doc = Document(
            text=text,
            metadata={
                "file_name": pdf_path.name,
                "file_path": str(pdf_path),
                "num_pages": len(reader.pages)
            }
        )
        
        return doc
    
    def load_papers(self, pdf_paths: List[str] = None) -> List[Document]:
        """
        Load multiple PDF papers.
        
        Args:
            pdf_paths: List of PDF file paths. If None, loads all PDFs in papers_dir
            
        Returns:
            List of Document objects
        """
        if pdf_paths is None:
            # Load all PDFs from papers directory
            pdf_paths = list(self.papers_dir.glob("*.pdf"))
        
        documents = []
        for pdf_path in pdf_paths:
            try:
                doc = self.load_paper(pdf_path)
                documents.append(doc)
                print(f"Loaded: {Path(pdf_path).name}")
            except Exception as e:
                print(f"Error loading {pdf_path}: {e}")
        
        return documents
    
    def upload_paper(self, source_path: str) -> str:
        """
        Upload a paper to the papers directory.
        
        Args:
            source_path: Path to the source PDF file
            
        Returns:
            Path to the uploaded file in papers directory
        """
        source_path = Path(source_path).resolve()
        
        if not source_path.exists():
            raise FileNotFoundError(f"Source file not found: {source_path}")
        
        if not source_path.suffix.lower() == '.pdf':
            raise ValueError("Only PDF files are supported")
        
        # Validate PDF content by attempting to read it
        try:
            reader = PdfReader(str(source_path))
            # Basic validation - check if we can access pages
            _ = len(reader.pages)
        except Exception as e:
            raise ValueError(f"Invalid PDF file: {e}")
        
        # Copy to papers directory
        dest_path = self.papers_dir / source_path.name
        
        # Avoid overwriting by adding a number suffix if needed
        counter = 1
        while dest_path.exists():
            stem = source_path.stem
            dest_path = self.papers_dir / f"{stem}_{counter}.pdf"
            counter += 1
        
        import shutil
        shutil.copy2(source_path, dest_path)
        
        print(f"Uploaded paper to: {dest_path}")
        return str(dest_path)
