from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from .models import AgentResult, ProjectContext
from .providers import LLMProvider, estimate_tokens
from . import templates


@dataclass
class Agent:
    name: str
    title: str
    role_prompt: str
    template_func: Callable[..., str]

    def run(self, ctx: ProjectContext, provider: LLMProvider, model: str | None = None) -> AgentResult:
        user_prompt = f"""
当前游戏开发上下文如下：
{ctx.context_brief()}

请以 {self.name} 的身份，输出 {self.title}。
"""
        provider_text = provider.generate(self.role_prompt, user_prompt, model=model)
        # 模板保证 mock 模式下也能产出完整可执行内容。
        try:
            content = self.template_func(ctx.game_idea)
        except TypeError:
            content = self.template_func()

        content = content.strip() + "\n\n---\nAgent 状态：" + provider_text.strip()
        result = AgentResult(
            agent_name=self.name,
            title=self.title,
            content=content,
            estimated_input_tokens=estimate_tokens(self.role_prompt + user_prompt),
            estimated_output_tokens=estimate_tokens(content),
        )
        ctx.add_result(result)
        return result


def build_agents() -> list[Agent]:
    return [
        Agent(
            name="ProducerAgent",
            title="项目概述与MVP范围",
            role_prompt="你是游戏制作人 Agent，负责项目定位、版本边界和团队协调。",
            template_func=templates.producer_template,
        ),
        Agent(
            name="GameDesignAgent",
            title="核心玩法拆解",
            role_prompt="你是游戏策划 Agent，负责核心玩法、系统机制和胜负条件。",
            template_func=templates.game_design_template,
        ),
        Agent(
            name="UnityDevAgent",
            title="Unity工程结构与核心脚本",
            role_prompt="你是 Unity 程序 Agent，负责 Unity 工程结构、C#脚本和挂载说明。",
            template_func=templates.unity_dev_template,
        ),
        Agent(
            name="ArtAgent",
            title="美术资源需求与AI绘图提示词",
            role_prompt="你是美术资源 Agent，负责角色、场景、UI、特效和AI绘图提示词。",
            template_func=templates.art_template,
        ),
        Agent(
            name="LevelDesignAgent",
            title="关卡设计方案",
            role_prompt="你是关卡设计 Agent，负责地图结构、玩家路径、敌人分布和奖励点。",
            template_func=templates.level_template,
        ),
        Agent(
            name="AudioAgent",
            title="音效与音乐方案",
            role_prompt="你是音效与音乐 Agent，负责BGM、SFX和触发时机。",
            template_func=templates.audio_template,
        ),
        Agent(
            name="QAAgent",
            title="测试方案与验收标准",
            role_prompt="你是测试 Agent，负责测试用例、Bug排查和版本验收。",
            template_func=templates.qa_template,
        ),
        Agent(
            name="DocAgent",
            title="版本路线与下一步行动",
            role_prompt="你是文档 Agent，负责整理路线图、任务看板和下一步行动。",
            template_func=templates.roadmap_template,
        ),
    ]