"""
Production usage example with error handling and retry logic.
"""

import time
from typing import List, Dict
from multi_ai_provider import AIRouter, ClaudeProvider, GPTProvider


def chat_with_retry(router: AIRouter, messages: List[Dict[str, str]],
                    model: str = None, max_retries: int = 3) -> str:
    """
    Send a chat message with automatic retry on failure.
    """
    for attempt in range(max_retries):
        try:
            return router.chat_completion(messages, model)
        except Exception as e:
            if attempt < max_retries - 1:
                print(f"Attempt {attempt + 1} failed, retrying...: {e}")
                time.sleep(1)
            else:
                raise e
    raise RuntimeError("All retries failed")


def main():
    # Initialize providers with API keys from environment
    claude = ClaudeProvider()
    gpt = GPTProvider()

    router = AIRouter(providers=[claude, gpt])

    # Example conversation
    conversation = [
        {"role": "user", "content": "What are the benefits of using multiple AI providers?"},
    ]

    try:
        response = chat_with_retry(router, conversation, model="claude-3-opus-20240229")
        print(f"Claude: {response}")

        # Get cost metrics
        print(f"\nUsage metrics: {router.get_metrics()}")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
