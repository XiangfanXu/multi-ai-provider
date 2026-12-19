"""
Cost optimization example - routing to the most cost-effective provider.
"""

from multi_ai_provider import AIRouter, ClaudeProvider, GPTProvider


class CostAwareRouter(AIRouter):
    """
    Router that prioritizes cost-effective models.
    """

    # Cost per 1M tokens (approximate)
    COSTS = {
        "claude-3-haiku": {"input": 0.25, "output": 1.25},
        "claude-3-sonnet": {"input": 3.00, "output": 15.00},
        "claude-3-opus": {"input": 15.00, "output": 75.00},
        "gpt-3.5-turbo": {"input": 0.50, "output": 1.50},
        "gpt-4": {"input": 30.00, "output": 60.00},
        "gpt-4o": {"input": 5.00, "output": 15.00},
    }

    def __init__(self, providers: list = None):
        super().__init__(providers)
        self.total_cost = 0.0

    def chat_completion(self, messages: list, model: str = None) -> str:
        """Chat completion with cost tracking."""
        provider = None

        if model:
            provider = self.select_provider(model)
        else:
            # Default to cheapest option
            provider = self._get_cheapest_provider()

        if not provider:
            raise ValueError(f"No provider found for model: {model}")

        result = provider.chat_completion(messages, model)
        self._track_cost(model, len(str(messages)), len(result))
        return result

    def _get_cheapest_provider(self) -> "BaseProvider":
        """Get the cheapest available provider."""
        # Simple implementation - return first provider
        return self.providers[0]

    def _track_cost(self, model: str, input_tokens: int, output_text: str):
        """Track costs based on token usage."""
        # Rough estimate: 1 token ≈ 4 characters
        input_cost = (input_tokens / 4000000) * self.COSTS.get(model, {}).get("input", 0)
        output_cost = (len(output_text) / 4000000) * self.COSTS.get(model, {}).get("output", 0)
        self.total_cost += input_cost + output_cost

    def get_cost_report(self) -> dict:
        """Get cost report."""
        return {
            "total_cost": self.total_cost,
            "metrics": self.get_metrics()
        }


def main():
    # Create cost-aware router
    router = CostAwareRouter()

    messages = [
        {"role": "user", "content": "Write a short Python function."}
    ]

    response = router.chat_completion(messages, model="claude-3-haiku")
    print(f"Response: {response}")

    print(f"Cost report: {router.get_cost_report()}")


if __name__ == "__main__":
    main()
