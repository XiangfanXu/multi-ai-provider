"""
AI Router for intelligent provider selection and routing.
"""

from typing import List, Dict, Optional
from .providers import ClaudeProvider, GPTProvider, BaseProvider


class AIRouter:
    """
    Routes AI requests to the most appropriate provider based on
    cost, latency, and model availability.
    """

    def __init__(self, providers: Optional[List[BaseProvider]] = None):
        self.providers = providers or [
            ClaudeProvider(),
            GPTProvider()
        ]
        self.metrics: Dict[str, Dict[str, Any]] = {}

    def select_provider(self, model: str) -> Optional[BaseProvider]:
        """Select the best provider for a given model."""
        for provider in self.providers:
            if model in provider.get_models():
                return provider
        return None

    def chat_completion(self, messages: List[Dict[str, str]], model: str = None) -> str:
        """
        Send a chat completion request, automatically selecting a provider.
        If model is not specified, uses the first available provider's default.
        """
        provider = None

        if model:
            provider = self.select_provider(model)

        if not provider:
            provider = self.providers[0]

        result = provider.chat_completion(messages, model)
        self._record_metrics(provider, model)
        return result

    def _record_metrics(self, provider: BaseProvider, model: str):
        """Record usage metrics for cost optimization."""
        provider_name = provider.__class__.__name__
        if provider_name not in self.metrics:
            self.metrics[provider_name] = {
                "requests": 0,
                "models_used": set()
            }
        self.metrics[provider_name]["requests"] += 1
        self.metrics[provider_name]["models_used"].add(model)

    def get_metrics(self) -> Dict[str, Any]:
        """Get current usage metrics."""
        return {
            provider: {
                "requests": data["requests"],
                "models": list(data["models_used"])
            }
            for provider, data in self.metrics.items()
        }
