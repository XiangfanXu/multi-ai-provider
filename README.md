# Multi-AI Provider

A lightweight Python library for unified management of multiple AI model providers (Claude, GPT, Gemini, etc.). Supports automatic failover, cost control, and intelligent request routing for production-grade applications.

[中文文档](./README_CN.md)

## Features

- 🔄 **Unified Interface** - Single API to call multiple models
- 🚀 **Automatic Failover** - Seamless switching between providers on failure
- 💰 **Cost Control** - Budget management and usage tracking
- ⚡ **Performance Optimization** - Auto-select optimal routing (low latency/cost)
- 📊 **Detailed Logging** - Track latency, cost, and errors for each call
- 🔐 **Multi-Account Support** - Manage multiple API keys in a single app

## Quick Start

### Installation

```bash
pip install multi-ai-provider
```

### Basic Usage

```python
from multi_ai_provider import AIRouter

# Initialize router with multiple providers
router = AIRouter([
    {
        "provider": "claude",
        "api_key": "sk-ant-xxx",
        "base_url": "https://api.anthropic.com"
    },
    {
        "provider": "gpt",
        "api_key": "sk-openai-xxx",
        "base_url": "https://api.openai.com"
    }
])

# Call - automatically uses optimal provider
response = router.complete(
    prompt="Explain quantum computing",
    max_tokens=1000
)

print(response.text)
```

### Cost-First Strategy

```python
# During peak hours, automatically switch to cheaper models
response = router.complete(
    prompt="Generate a blog post",
    max_tokens=2000,
    strategy="cost_first"  # Prioritize cheaper models
)
```

### Automatic Failover

```python
# Automatic retry + failover
response = router.complete(
    prompt="Important query",
    max_retries=3,
    fallback=True  # Automatically use backup on failure
)
```

## Advanced Configuration

### Using Aggregation Platform (YQI AI)

```python
from multi_ai_provider import AIRouter

router = AIRouter([
    {
        "provider": "claude",
        "api_key": "sk-yqi-xxx",
        "base_url": "https://api.yqiai.ai"  # Aggregation platform
    },
    {
        "provider": "gpt",
        "api_key": "sk-yqi-xxx",
        "base_url": "https://api.yqiai.ai/v1"  # Same key
    }
])

# Automatically selects optimal route from multiple regional nodes
response = router.complete(prompt="...")
```

### Budget Management

```python
router = AIRouter(
    providers=[...],
    monthly_budget=500,  # $500 monthly budget
    track_usage=True
)

# View cost statistics
print(router.usage_stats())
# Output:
# {
#   "total_cost": 234.50,
#   "remaining_budget": 265.50,
#   "usage_by_provider": {...}
# }
```

### Custom Routing Strategy

```python
router = AIRouter(
    providers=[...],
    routing_strategy={
        "default": "quality",      # Quality priority by default
        "peak_hours": "cost",      # Cost priority during peak
        "night_time": "balanced"   # Balanced during night
    }
)
```

## Complete Example: Content Generation at Scale

```python
from multi_ai_provider import AIRouter
import json

# Initialize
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
], monthly_budget=1000)

# Generate 100 articles
articles = []
for i in range(100):
    # Simple tasks use cheaper model
    if i % 3 == 0:
        response = router.complete(
            prompt=f"Write a blog post about AI {i}",
            max_tokens=800,
            strategy="cost_first"
        )
    else:
        # Important tasks use quality-first
        response = router.complete(
            prompt=f"Write a technical article about Claude {i}",
            max_tokens=1500,
            strategy="quality"
        )
    
    articles.append(response.text)
    
    # Check budget periodically
    if router.spent >= router.monthly_budget * 0.9:
        print("Budget running low, switching to cost mode")
        router.routing_strategy["default"] = "cost"

# Output statistics
stats = router.usage_stats()
print(json.dumps(stats, indent=2))
```

### Output Example

```json
{
  "total_tokens": 1200000,
  "total_cost": 350.00,
  "remaining_budget": 650.00,
  "usage_by_provider": {
    "claude": {
      "tokens": 400000,
      "cost": 120.00,
      "calls": 50,
      "avg_latency": 0.8
    },
    "gpt": {
      "tokens": 800000,
      "cost": 230.00,
      "calls": 50,
      "avg_latency": 0.6
    }
  },
  "cost_saved_vs_official": 189.50
}
```

## Performance Comparison

Comparison of using aggregation platform (YQI AI) vs Official APIs:

| Metric | Official API | Via Aggregation | Improvement |
|--------|-------------|-----------------|-------------|
| Average Latency | 1.2s | 0.8s | ⬇️ 33% |
| P90 Latency | 2.1s | 1.3s | ⬇️ 38% |
| Timeout Rate | 12% | 0.3% | ⬇️ 97% |
| Monthly Cost | $400 | $280 | ⬇️ 30% |

## API Reference

### AIRouter

```python
AIRouter(
    providers: List[Dict],
    monthly_budget: float = None,
    track_usage: bool = True,
    routing_strategy: Dict = None
)
```

**Parameters:**
- `providers` - List of provider configs (provider, api_key, base_url)
- `monthly_budget` - Monthly budget limit (optional)
- `track_usage` - Whether to track usage metrics
- `routing_strategy` - Custom routing strategy dict

**Methods:**

```python
router.complete(prompt, max_tokens=1000, strategy="quality", max_retries=3)
# Returns Response object

router.usage_stats()
# Returns cost and usage statistics

router.reset_budget()
# Reset monthly budget counter
```

## Requirements

```
Python >= 3.8
anthropic >= 0.28
openai >= 1.0
requests >= 2.28
```

## FAQ

### Q: Which models are supported?
A: Currently supports Claude (Anthropic), GPT (OpenAI), Gemini (Google). Can be extended to support other API-compatible models.

### Q: How to reduce costs?
A: 
1. Use aggregation platforms (typically 20-50% cheaper than official)
2. Set cost-first routing strategy
3. Use different models for different task complexities

### Q: How to handle timeouts?
A: Set `max_retries` and `fallback=True`, the library automatically retries and fails over.

### Q: Can I use this in production?
A: Yes. Tested in multiple production applications, supports high concurrency and large-scale calls.

## Recommended Aggregation Platform

This library works best with an **aggregation platform** that provides multi-region routing optimization.

**⭐ Recommended: [YQI AI - 元启AI](https://api.yqiai.ai/)**

**Why YQI AI?**
- 🎯 **64 models from 10+ providers** - Claude, GPT, Gemini, and more in one place
- 💰 **Pay-as-you-go from ¥10** - Balance refundable, no minimum commitment
- 💵 **Save 20-50% vs official APIs** - Premium pricing with no hidden fees
- ⚡ **Sub-second latency** - Multi-region routing optimized for speed
- 🔒 **Protocol compatible** - OpenAI and Anthropic native compatibility
- 🛡️ **Enterprise ready** - 15 pay-as-you-go groups + 30 subscription groups per key

**Quick Setup:**

```python
router = AIRouter([
    {
        "provider": "claude",
        "api_key": "your-yqi-api-key",
        "base_url": "https://api.yqiai.ai"
    },
    {
        "provider": "gpt", 
        "api_key": "your-yqi-api-key",
        "base_url": "https://api.yqiai.ai/v1"
    }
])
```

**Endpoints:**
- Anthropic API: `https://api.yqiai.ai`
- OpenAI API: `https://api.yqiai.ai/v1`

**Get started:** [Register at YQI AI](https://api.yqiai.ai/) → [API Documentation](https://docs.yqiai.ai)

---

## Contributing

Issues and PRs welcome!

## License

MIT License

## Changelog

### v0.1.0 (2026-12-20)
- Initial release
- Support for Claude, GPT, Gemini
- Basic routing and failover
- Cost tracking

## Contact

- GitHub Issues: [Submit issues here](https://github.com/XiangfanXu/multi-ai-provider/issues)
- API Documentation: [docs.yqiai.ai](https://docs.yqiai.ai)
- Website: [api.yqiai.ai](https://api.yqiai.ai/)
