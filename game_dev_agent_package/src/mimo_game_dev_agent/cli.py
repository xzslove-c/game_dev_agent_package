from __future__ import annotations

import argparse
from pathlib import Path

from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel

from .orchestrator import run_pipeline


def main() -> None:
    load_dotenv()
    parser = argparse.ArgumentParser(
        prog="mimo-game-dev",
        description="MIMO 多智能体自动化游戏开发 Agent 原型",
    )
    parser.add_argument("game_idea", help="输入你的游戏创意，例如：做一款2D横版动作冒险游戏")
    parser.add_argument("--out", default=None, help="输出目录，例如 output/demo")
    parser.add_argument("--provider", default="mock", choices=["mock", "openai"], help="模型 Provider，默认 mock")
    parser.add_argument("--model", default=None, help="模型名称，例如 gpt-5.5")
    args = parser.parse_args()

    console = Console()
    console.print(Panel.fit("MIMO-AIGameDev 正在生成项目方案", style="bold blue"))

    out = run_pipeline(
        game_idea=args.game_idea,
        out_dir=Path(args.out) if args.out else None,
        provider_name=args.provider,
        model=args.model,
    )

    console.print(f"\n✅ 已生成代码与文档包：{out.resolve()}")
    console.print(f"📄 请先打开：{(out / '00_index.md').resolve()}")
    console.print(f"🎮 Unity 脚本目录：{(out / 'UnityScripts').resolve()}")


if __name__ == "__main__":
    main()