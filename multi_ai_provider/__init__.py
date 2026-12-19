"""
multi-ai-provider - A unified library for managing multiple AI providers.

This library provides a unified interface for interacting with various AI
providers like Claude, ChatGPT, and others.
"""

from .router import AIRouter
from .providers import ClaudeProvider, GPTProvider

__version__ = "0.1.0"
__all__ = ["AIRouter", "ClaudeProvider", "GPTProvider"]
