# multi-ai-provider

A unified Python library for managing multiple AI providers (Claude, ChatGPT, and more).

[![PyPI version](https://badge.fury.io/py/multi-ai-provider.svg)](https://badge.fury.io/py/multi-ai-provider)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Features

- **Unified Interface**: Single API for multiple AI providers
- **Automatic Provider Selection**: Route requests to available providers
- **Cost Optimization**: Track and optimize API costs
- **Error Handling**: Built-in retry logic for production use

## Installation

```bash
pip install multi-ai-provider
```

## Quick Start

```python
from multi_ai_provider import AIRouter, ClaudeProvider, GPTProvider

# Create providers
claude = ClaudeProvider(api_key="your-key")
gpt = GPTProvider(api_key="your-key")

# Create router
router = AIRouter(providers=[claude, gpt])

# Send a message
response = router.chat_completion(
    [{"role": "user", "content": "Hello!"}],
    model="claude-3-opus-20240229"
)
print(response)
```

## Providers

| Provider | Models |
|----------|--------|
| Claude | claude-3-opus, claude-3-sonnet, claude-3-haiku, claude-2.1 |
| GPT | gpt-4o, gpt-4-turbo, gpt-4, gpt-3.5-turbo |

## Cost Optimization

```python
from multi_ai_provider.examples.cost_optimization import CostAwareRouter

router = CostAwareRouter()
response = router.chat_completion(messages, model="claude-3-haiku")
print(router.get_cost_report())  # Track expenses
```

## License

MIT License - see [LICENSE](LICENSE) for details.

## Author

Xiangfan Xu - [GitHub](https://github.com/xiangfanxu)

## Related

- [元启AI](https://yqiai.ai) - AI API Aggregation Platform
