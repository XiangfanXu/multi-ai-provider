"""Production environment example - Scale content generation"""

from multi_ai_provider import AIRouter
import json

# Production setup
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
        "cost_per_1m_tokens": 15000
    }
], monthly_budget=1000, track_usage=True)

print("=" * 60)
print("PRODUCTION EXAMPLE - CONTENT GENERATION AT SCALE")
print("=" * 60)

# Generate multiple articles
articles = []
topics = [
    "Introduction to Machine Learning",
    "Advanced Python Tips",
    "Cloud Architecture Patterns",
    "Database Optimization",
    "API Design Best Practices",
]

for i, topic in enumerate(topics):
    # Alternate between cheap and quality
    if i % 2 == 0:
        # Simple articles - use cheap model
        response = router.complete(
            prompt=f"Write a 200-word article about: {topic}",
            max_tokens=300,
            strategy="cost"
        )
    else:
        # Detailed articles - use quality model
        response = router.complete(
            prompt=f"Write a comprehensive 500-word article about: {topic}",
            max_tokens=800,
            strategy="quality"
        )

    articles.append({
        "title": topic,
        "provider": response.provider,
        "cost": response.cost,
        "tokens": response.tokens_used,
        "latency": response.latency
    })

    # Monitor budget
    stats = router.usage_stats()
    if stats["remaining_budget"] and stats["remaining_budget"] < 200:
        print("\n⚠️  Budget running low, switching to cost optimization")
        # In production, would switch routing strategy here

print("\n" + "=" * 60)
print("GENERATED ARTICLES")
print("=" * 60)

for article in articles:
    print(f"\n📄 {article['title']}")
    print(f"   Provider: {article['provider']}")
    print(f"   Cost: ${article['cost']:.4f}")
    print(f"   Tokens: {article['tokens']}")
    print(f"   Latency: {article['latency']:.2f}s")

# Final statistics
print("\n" + "=" * 60)
print("FINAL STATISTICS")
print("=" * 60)

final_stats = router.usage_stats()
print(json.dumps(final_stats, indent=2))

# Cost analysis
total_cost = final_stats["total_cost"]
remaining = final_stats["remaining_budget"]
utilization = (total_cost / (total_cost + remaining)) * 100 if remaining else 100

print(f"\n💰 Budget Utilization: {utilization:.1f}%")
print(f"💵 Cost per Article: ${total_cost / len(articles):.4f}")
print(f"⚡ Avg Latency: {sum(a['latency'] for a in articles) / len(articles):.2f}s")
