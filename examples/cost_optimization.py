"""Cost optimization example"""

from multi_ai_provider import AIRouter
import json

# Initialize with cost tracking
router = AIRouter([
    {
        "provider": "claude",
        "api_key": "sk-yqi-xxx",
        "base_url": "https://api.yqiai.ai",
        "cost_per_1m_tokens": 30000
    },
    {
        "provider": "gpt",
        "api_key": "sk-yqi-xxx",
        "base_url": "https://api.yqiai.ai/v1",
        "cost_per_1m_tokens": 15000  # Cheaper
    }
], monthly_budget=500, track_usage=True)

# Generate multiple completions with different strategies
prompts = [
    ("Simple question", "What is 2+2?"),
    ("Complex question", "Explain quantum entanglement in detail"),
    ("Creative task", "Write a short story about AI"),
]

print("=" * 60)
print("COST OPTIMIZATION EXAMPLE")
print("=" * 60)

for task_type, prompt in prompts:
    if "Simple" in task_type:
        # Use cheap model for simple tasks
        response = router.complete(
            prompt=prompt,
            max_tokens=100,
            strategy="cost"
        )
    else:
        # Use quality model for complex tasks
        response = router.complete(
            prompt=prompt,
            max_tokens=500,
            strategy="quality"
        )

    print(f"\nTask: {task_type}")
    print(f"Provider: {response.provider}")
    print(f"Cost: ${response.cost:.4f}")
    print(f"Latency: {response.latency:.2f}s")

# Print statistics
print("\n" + "=" * 60)
print("USAGE STATISTICS")
print("=" * 60)
stats = router.usage_stats()
print(json.dumps(stats, indent=2))

remaining = stats["remaining_budget"]
print(f"\nRemaining Budget: ${remaining:.2f}")
print(f"Cost Efficiency: {stats['total_tokens'] / stats['total_cost']:.0f} tokens per dollar")
