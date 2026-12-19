"""Core AIRouter implementation"""

import logging
from typing import List, Dict, Optional, Any
from datetime import datetime
import json

logger = logging.getLogger(__name__)


class Response:
    """Unified response object from any provider"""

    def __init__(self, text: str, provider: str, tokens_used: int, latency: float, cost: float):
        self.text = text
        self.provider = provider
        self.tokens_used = tokens_used
        self.latency = latency
        self.cost = cost
        self.timestamp = datetime.now()


class AIRouter:
    """Main router for managing multiple AI providers"""

    def __init__(self, providers: List[Dict], monthly_budget: Optional[float] = None,
                 track_usage: bool = True, routing_strategy: Optional[Dict] = None):
        """
        Initialize AIRouter with multiple providers

        Args:
            providers: List of provider configs
            monthly_budget: Monthly budget limit
            track_usage: Whether to track usage
            routing_strategy: Custom routing strategy
        """
        self.providers = providers
        self.monthly_budget = monthly_budget
        self.track_usage = track_usage
        self.routing_strategy = routing_strategy or {"default": "quality"}
        self.spent = 0.0
        self.usage_history = []
        self.current_month_start = datetime.now()

    def complete(self, prompt: str, max_tokens: int = 1000, strategy: str = "quality",
                 max_retries: int = 3, fallback: bool = True) -> Response:
        """
        Make a completion request using optimal provider

        Args:
            prompt: User prompt
            max_tokens: Max tokens to generate
            strategy: Routing strategy (quality, cost, balanced)
            max_retries: Max retry attempts
            fallback: Enable fallback on failure

        Returns:
            Response object
        """

        # Select provider based on strategy
        selected_provider = self._select_provider(strategy)

        # Try to complete with retries
        for attempt in range(max_retries):
            try:
                response = self._call_provider(selected_provider, prompt, max_tokens)

                # Track usage
                if self.track_usage:
                    self._track_usage(response)

                return response

            except Exception as e:
                logger.warning(f"Provider {selected_provider.get('provider')} failed: {str(e)}")

                if attempt < max_retries - 1:
                    logger.info(f"Retrying... (attempt {attempt + 1}/{max_retries})")
                    continue
                elif fallback and len(self.providers) > 1:
                    logger.info("Failing over to backup provider")
                    # Try different provider
                    for backup in self.providers:
                        if backup != selected_provider:
                            try:
                                response = self._call_provider(backup, prompt, max_tokens)
                                if self.track_usage:
                                    self._track_usage(response)
                                return response
                            except:
                                continue

                raise Exception("All providers failed")

    def _select_provider(self, strategy: str) -> Dict:
        """Select best provider based on strategy"""

        strategy = strategy or self.routing_strategy.get("default", "quality")

        if strategy == "cost":
            # Sort by cost per token (ascending)
            return sorted(self.providers,
                         key=lambda p: p.get("cost_per_1m_tokens", 100000))[0]
        elif strategy == "balanced":
            # Round-robin or cost/quality balance
            return self.providers[0]
        else:  # quality (default)
            return self.providers[0]

    def _call_provider(self, provider: Dict, prompt: str, max_tokens: int) -> Response:
        """Call specific provider"""

        from .providers import ClaudeProvider, GPTProvider

        provider_type = provider.get("provider", "").lower()
        api_key = provider.get("api_key")
        base_url = provider.get("base_url")

        if provider_type == "claude":
            p = ClaudeProvider(base_url, api_key)
        elif provider_type == "gpt":
            p = GPTProvider(base_url, api_key)
        else:
            raise ValueError(f"Unknown provider: {provider_type}")

        return p.complete(prompt, max_tokens)

    def _track_usage(self, response: Response):
        """Track usage for cost management"""
        self.spent += response.cost
        self.usage_history.append({
            "provider": response.provider,
            "tokens": response.tokens_used,
            "cost": response.cost,
            "latency": response.latency,
            "timestamp": response.timestamp.isoformat()
        })

        # Check budget
        if self.monthly_budget and self.spent >= self.monthly_budget:
            logger.warning(f"Monthly budget exceeded: ${self.spent:.2f} / ${self.monthly_budget:.2f}")

    def usage_stats(self) -> Dict[str, Any]:
        """Get usage statistics"""

        total_tokens = sum(h["tokens"] for h in self.usage_history)
        total_cost = sum(h["cost"] for h in self.usage_history)

        # Group by provider
        by_provider = {}
        for h in self.usage_history:
            provider = h["provider"]
            if provider not in by_provider:
                by_provider[provider] = {
                    "tokens": 0,
                    "cost": 0,
                    "calls": 0,
                    "latencies": []
                }
            by_provider[provider]["tokens"] += h["tokens"]
            by_provider[provider]["cost"] += h["cost"]
            by_provider[provider]["calls"] += 1
            by_provider[provider]["latencies"].append(h["latency"])

        # Calculate average latency per provider
        for provider in by_provider:
            if by_provider[provider]["latencies"]:
                avg_latency = sum(by_provider[provider]["latencies"]) / len(by_provider[provider]["latencies"])
                by_provider[provider]["avg_latency"] = round(avg_latency, 2)
                del by_provider[provider]["latencies"]

        return {
            "total_tokens": total_tokens,
            "total_cost": round(total_cost, 2),
            "remaining_budget": round(self.monthly_budget - self.spent, 2) if self.monthly_budget else None,
            "usage_by_provider": by_provider,
            "calls_count": len(self.usage_history)
        }

    def reset_budget(self):
        """Reset monthly budget counter"""
        self.spent = 0.0
        self.usage_history = []
        self.current_month_start = datetime.now()
        logger.info("Budget reset")
