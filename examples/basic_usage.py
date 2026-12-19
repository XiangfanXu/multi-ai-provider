"""Basic usage example"""

from multi_ai_provider import AIRouter

# Initialize router with multiple providers
router = AIRouter([
    {
        "provider": "claude",
        "api_key": "sk-ant-xxx",  # Replace with your key
        "base_url": "https://api.anthropic.com"
    },
    {
        "provider": "gpt",
        "api_key": "sk-openai-xxx",  # Replace with your key
        "base_url": "https://api.openai.com"
    }
])

# Simple completion
response = router.complete(
    prompt="What is quantum computing?",
    max_tokens=500
)

print(f"Provider: {response.provider}")
print(f"Response: {response.text}")
print(f"Tokens: {response.tokens_used}")
print(f"Latency: {response.latency:.2f}s")
print(f"Cost: ${response.cost:.4f}")
