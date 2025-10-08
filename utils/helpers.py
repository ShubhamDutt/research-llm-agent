"""Utility functions for the research agent."""

from typing import Dict, List
import re


def format_research_output(research_data: Dict) -> str:
    """
    Format research data for display.
    
    Args:
        research_data: Dictionary containing research results
        
    Returns:
        Formatted string
    """
    output = []
    output.append(f"# Research Report: {research_data['topic']}\n")
    
    output.append("## Research Questions\n")
    for i, question in enumerate(research_data['questions'], 1):
        output.append(f"{i}. {question}")
    
    output.append("\n## Findings\n")
    for question, finding in research_data['findings'].items():
        output.append(f"### {question}\n")
        output.append(f"{finding}\n")
    
    output.append("\n## Compiled Report\n")
    output.append(research_data['report'])
    
    return "\n".join(output)


def validate_api_keys() -> Dict[str, bool]:
    """
    Validate that required API keys are set.
    
    Returns:
        Dictionary with validation results
    """
    import os
    
    results = {
        "composio": bool(os.getenv("COMPOSIO_API_KEY")),
        "openai": bool(os.getenv("OPENAI_API_KEY")),
    }
    
    return results


def clean_text(text: str) -> str:
    """
    Clean and format text for better readability.
    
    Args:
        text: Input text
        
    Returns:
        Cleaned text
    """
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    
    # Remove extra newlines
    text = re.sub(r'\n{3,}', '\n\n', text)
    
    return text.strip()