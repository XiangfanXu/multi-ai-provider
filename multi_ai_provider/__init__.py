"""Multi-AI Provider - Unified interface for multiple AI models"""

from .router import AIRouter
from .providers import BaseProvider, ClaudeProvider, GPTProvider

__version__ = "0.1.0"
__author__ = "YQI AI"
__all__ = ["AIRouter", "BaseProvider", "ClaudeProvider", "GPTProvider"]
