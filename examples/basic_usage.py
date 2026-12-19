"""
Basic usage example for multi-ai-provider.
"""

from multi_ai_provider import AIRouter, ClaudeProvider, GPTProvider


def main():
    # Create providers
    claude = ClaudeProvider(api_key="your-claude-api-key")
    gpt = GPTProvider(api_key="your-openai-api-key")

    # Create router with providers
    router = AIRouter(providers=[claude, gpt])

    # Send a message
    messages = [
        {"role": "user", "content": "Hello, how are you?"}
    ]

    # Automatic provider selection based on model
    response = router.chat_completion(messages, model="claude-3-opus-20240229")
    print(f"Claude response: {response}")

    # Switch to GPT
    response = router.chat_completion(messages, model="gpt-4")
    print(f"GPT response: {response}")

    # Get usage metrics
    print(f"Metrics: {router.get_metrics()}")


if __name__ == "__main__":
    main()
