from __future__ import annotations

import os
from typing import Optional


class LLMProvider:
    def generate(self, system_prompt: str, user_prompt: str, model: Optional[str] = None) -> str:
        raise NotImplementedError


class MockProvider(LLMProvider):
    """不依赖外部 API 的模拟 Provider，用于跑通流程和申请演示。"""

    def generate(self, system_prompt: str, user_prompt: str, model: Optional[str] = None) -> str:
        # 返回一个可控的简短模拟结果。真正的结构化内容由各 Agent 模板补全。
        return "已根据输入完成分析，并生成可执行方案。"


class OpenAIProvider(LLMProvider):
    """可选：使用 OpenAI Responses API。没有 Key 时请用 MockProvider。"""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise RuntimeError("未找到 OPENAI_API_KEY。请设置环境变量，或使用 --provider mock。")

    def generate(self, system_prompt: str, user_prompt: str, model: Optional[str] = None) -> str:
        from openai import OpenAI

        client = OpenAI(api_key=self.api_key)
        chosen_model = model or os.getenv("OPENAI_MODEL", "gpt-5.5")

        response = client.responses.create(
            model=chosen_model,
            input=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )

        # 新版 SDK 通常提供 output_text；保留 fallback，方便兼容。
        if hasattr(response, "output_text") and response.output_text:
            return response.output_text

        try:
            return response.output[0].content[0].text
        except Exception:
            return str(response)


def estimate_tokens(text: str) -> int:
    """粗略估算 Token：中文/英文混合场景下用于申请材料展示即可。"""
    if not text:
        return 0
    return max(1, int(len(text) / 1.8))