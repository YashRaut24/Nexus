# Nexus/test_tools.py
import sys
import os

# Explicitly add current directory to Python module search path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from mcp_server.tools import web_search, calculate, read_file

print("--- Testing Web Search ---")
print(web_search("FastAPI Python", max_results=1))

print("\n--- Testing Calculator ---")
print(calculate("12 * (4 + 5) ^ 2"))

print("\n--- Testing File Reader ---")
print(read_file("requirements.txt"))