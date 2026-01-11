from typing import List
import re

class investor_parser:
    @staticmethod
    def parse_websites(data: str) -> List[str]:
        """Extracts URLs from a string or file content."""
        # Simple regex for URLs
        url_pattern = r'https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+'
        urls = re.findall(url_pattern, data)
        return list(set(urls)) # Remove duplicates

    @staticmethod
    def load_from_file(path: str) -> List[str]:
        """Loads websites from a file (one per line or comma separated)."""
        try:
            with open(path, 'r') as f:
                content = f.read()
                return investor_parser.parse_websites(content)
        except Exception as e:
            print(f"Error loading investors: {e}")
            return []
