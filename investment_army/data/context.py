import os
from pathlib import Path
from typing import Dict, List

class context_parser:
    @staticmethod
    def parse_directory(path: str) -> str:
        """Reads all text files in a directory and combines them into a context string."""
        context = []
        p = Path(path)
        if not p.exists():
            return f"Error: Path {path} does not exist."
        
        if p.is_file():
            return p.read_text(errors='ignore')

        for file in p.rglob('*'):
            if file.is_file() and file.suffix in ['.md', '.txt', '.pdf', '.doc', '.docx']:
                try:
                    # Simple text reading for now
                    content = file.read_text(errors='ignore')
                    context.append(f"--- File: {file.name} ---\n{content}\n")
                except Exception as e:
                    context.append(f"--- File: {file.name} (Error reading: {e}) ---\n")
        
        return "\n".join(context)

    @staticmethod
    def parse_seed(seed: str) -> str:
        """Returns the seed idea as the context."""
        return seed
