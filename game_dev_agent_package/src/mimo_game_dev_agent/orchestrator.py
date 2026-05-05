from __future__ import annotations

import datetime as dt
from pathlib import Path
from typing import Optional

from .agents import build_agents
from .models import ProjectContext
from .providers import MockProvider, OpenAIProvider, LLMProvider
from .render import render_project
from .templates import project_name_from_idea


def get_provider(name: str) -> LLMProvider:
    if name == "mock":
        return MockProvider()
    if name == "openai":
        return OpenAIProvider()
    raise ValueError(f"未知 provider：{name}，可选：mock/openai")


def run_pipeline(
    game_idea: str,
    out_dir: Optional[Path] = None,
    provider_name: str = "mock",
    model: Optional[str] = None,
) -> Path:
    provider = get_provider(provider_name)
    project_name = project_name_from_idea(game_idea)

    ctx = ProjectContext(
        game_idea=game_idea,
        project_name=project_name,
        assumptions=[
            "优先完成 2D Unity MVP Demo",
            "先使用占位美术，保证核心循环可玩",
            "目标是让小团队在 1-2 周内完成第一个可展示版本",
        ],
    )

    for agent in build_agents():
        agent.run(ctx, provider=provider, model=model)

    if out_dir is None:
        stamp = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
        out_dir = Path("output") / f"run_{stamp}"

    render_project(ctx, Path(out_dir))
    return Path(out_dir)