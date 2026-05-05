from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class AgentResult:
    agent_name: str
    title: str
    content: str
    estimated_input_tokens: int = 0
    estimated_output_tokens: int = 0


@dataclass
class ProjectContext:
    game_idea: str
    project_name: str = "MIMO Unity Game Demo"
    language: str = "zh-CN"
    assumptions: List[str] = field(default_factory=list)
    agent_outputs: Dict[str, AgentResult] = field(default_factory=dict)

    def add_result(self, result: AgentResult) -> None:
        self.agent_outputs[result.agent_name] = result

    def context_brief(self) -> str:
        parts = [
            f"项目名称：{self.project_name}",
            f"游戏创意：{self.game_idea}",
        ]
        if self.assumptions:
            parts.append("当前假设：" + "；".join(self.assumptions))
        for name, result in self.agent_outputs.items():
            parts.append(f"\n[{name}]\n{result.content[:1200]}")
        return "\n".join(parts)