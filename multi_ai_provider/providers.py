"""
AI Provider implementations for multi-ai-provider library.
"""

import os
from typing import Optional, List, Dict, Any


class BaseProvider:
    """Base class for all AI providers."""

    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None):
        self.api_key = api_key or os.getenv(f"{self.__class__.__name__.upper()}_API_KEY")
        self.base_url = base_url or self._default_base_url()

    def _default_base_url(self) -> str:
        """Return the default base URL for the provider."""
        raise NotImplementedError

    def chat_completion(self, messages: List[Dict[str, str]], model: str) -> str:
        """Send a chat completion request."""
        raise NotImplementedError

    def get_models(self) -> List[str]:
        """Get list of available models."""
        raise NotImplementedError


class ClaudeProvider(BaseProvider):
    """Provider for Anthropic Claude API."""

    def _default_base_url(self) -> str:
        return "https://api.anthropic.com/v1"

    def chat_completion(self, messages: List[Dict[str, str]], model: str = "claude-3-opus-20240229") -> str:
        """Send a chat completion request to Claude."""
        import requests

        payload = {
            "model": model,
            "messages": messages,
            "max_tokens": 4096
        }

        headers = {
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json"
        }

        response = requests.post(f"{self.base_url}/messages", json=payload, headers=headers)
        response.raise_for_status()

        return response.json()["content"][0]["text"]

    def get_models(self) -> List[str]:
        """Get list of Claude models."""
        return [
            "claude-3-opus-20240229",
            "claude-3-sonnet-20240229",
            "claude-3-haiku-20240307",
            "claude-2.1",
            "claude-2.0",
            "claude-instant-1.2"
        ]


class GPTProvider(BaseProvider):
    """Provider for OpenAI ChatGPT API."""

    def _default_base_url(self) -> str:
        return "https://api.openai.com/v1"

    def chat_completion(self, messages: List[Dict[str, str]], model: str = "gpt-4") -> str:
        """Send a chat completion request to GPT."""
        import requests

        payload = {
            "model": model,
            "messages": messages,
            "max_tokens": 4096
        }

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "content-type": "application/json"
        }

        response = requests.post(f"{self.base_url}/chat/completions", json=payload, headers=headers)
        response.raise_for_status()

        return response.json()["choices"][0]["message"]["content"]

    def get_models(self) -> List[str]:
        """Get list of GPT models."""
        return [
            "gpt-4o",
            "gpt-4-turbo",
            "gpt-4",
            "gpt-3.5-turbo",
            "gpt-3.5-turbo-16k"
        ]
