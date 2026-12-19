"""Provider implementations for different AI services"""

import time
import logging
from abc import ABC, abstractmethod
from anthropic import Anthropic
from openai import OpenAI

from .router import Response

logger = logging.getLogger(__name__)


class BaseProvider(ABC):
    """Base class for AI providers"""

    def __init__(self, base_url: str, api_key: str):
        self.base_url = base_url
        self.api_key = api_key
        self.name = "base"

    @abstractmethod
    def complete(self, prompt: str, max_tokens: int) -> Response:
        """Generate completion"""
        pass

    def _estimate_tokens(self, text: str) -> int:
        """Rough token estimation (1 token ≈ 4 characters)"""
        return int(len(text) / 4)


class ClaudeProvider(BaseProvider):
    """Claude (Anthropic) provider"""

    def __init__(self, base_url: str, api_key: str):
        super().__init__(base_url, api_key)
        self.name = "claude"
        self.model = "claude-opus"
        self.client = Anthropic(api_key=api_key, base_url=base_url)
        self.cost_per_1m_tokens = 30000  # $30 per 1M tokens

    def complete(self, prompt: str, max_tokens: int) -> Response:
        """Generate completion using Claude"""

        start_time = time.time()

        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            text = response.content[0].text
            latency = time.time() - start_time

            # Estimate tokens and cost
            input_tokens = self._estimate_tokens(prompt)
            output_tokens = self._estimate_tokens(text)
            total_tokens = input_tokens + output_tokens
            cost = (total_tokens / 1_000_000) * self.cost_per_1m_tokens

            logger.info(f"Claude: {total_tokens} tokens, {latency:.2f}s, ${cost:.4f}")

            return Response(
                text=text,
                provider="claude",
                tokens_used=total_tokens,
                latency=latency,
                cost=cost
            )

        except Exception as e:
            logger.error(f"Claude API error: {str(e)}")
            raise


class GPTProvider(BaseProvider):
    """GPT (OpenAI) provider"""

    def __init__(self, base_url: str, api_key: str):
        super().__init__(base_url, api_key)
        self.name = "gpt"
        self.model = "gpt-4o-mini"
        self.client = OpenAI(api_key=api_key, base_url=base_url)
        self.cost_per_1m_tokens = 15000  # $15 per 1M tokens (cheaper)

    def complete(self, prompt: str, max_tokens: int) -> Response:
        """Generate completion using GPT"""

        start_time = time.time()

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                max_tokens=max_tokens,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            text = response.choices[0].message.content
            latency = time.time() - start_time

            # Estimate tokens and cost
            input_tokens = self._estimate_tokens(prompt)
            output_tokens = self._estimate_tokens(text)
            total_tokens = input_tokens + output_tokens
            cost = (total_tokens / 1_000_000) * self.cost_per_1m_tokens

            logger.info(f"GPT: {total_tokens} tokens, {latency:.2f}s, ${cost:.4f}")

            return Response(
                text=text,
                provider="gpt",
                tokens_used=total_tokens,
                latency=latency,
                cost=cost
            )

        except Exception as e:
            logger.error(f"GPT API error: {str(e)}")
            raise


class GeminiProvider(BaseProvider):
    """Gemini (Google) provider - placeholder"""

    def __init__(self, base_url: str, api_key: str):
        super().__init__(base_url, api_key)
        self.name = "gemini"
        self.model = "gemini-pro"
        self.cost_per_1m_tokens = 20000  # $20 per 1M tokens

    def complete(self, prompt: str, max_tokens: int) -> Response:
        """Generate completion using Gemini"""
        # TODO: Implement Gemini API
        raise NotImplementedError("Gemini provider coming soon")
