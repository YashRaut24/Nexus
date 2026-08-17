# Nexus/mcp_server/tools/file_reader.py
import os

def read_file(file_path: str) -> str:
    """Reads content from a local text file within the project workspace."""
    try:
        # Convert path to absolute path
        abs_path = os.path.abspath(file_path)
        
        if not os.path.exists(abs_path):
            return f"Error: File not found at path '{file_path}'"
        
        if not os.path.isfile(abs_path):
            return f"Error: Path '{file_path}' is a directory, not a file."
        
        # Limit read size to avoid flooding LLM context (max 10,000 chars)
        with open(abs_path, 'r', encoding='utf-8') as f:
            content = f.read(10000)
            if len(content) == 10000:
                content += "\n\n[... File truncated after 10,000 characters ...]"
            return content
            
    except Exception as e:
        return f"Error reading file: {str(e)}"