"""Exposes tool functions for the MCP server."""
from .search import web_search
from .calculator import calculate
from .file_reader import read_file

__all__ = ["web_search", "calculate", "read_file"]