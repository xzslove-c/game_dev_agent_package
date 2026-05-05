from __future__ import annotations

import csv
import shutil
from pathlib import Path
from typing import Iterable

from .models import ProjectContext, AgentResult
from .templates import next_actions_template, task_board_rows


FILE_MAP = {
    "ProducerAgent": "01_project_overview.md",
    "GameDesignAgent": "03_core_gameplay.md",
    "UnityDevAgent": "04_unity_project_structure.md",
    "ArtAgent": "06_art_prompts.md",
    "LevelDesignAgent": "07_level_design.md",
    "AudioAgent": "08_audio_plan.md",
    "QAAgent": "09_test_plan.md",
    "DocAgent": "10_roadmap.md",
}


def write_markdown(path: Path, title: str, content: str) -> None:
    path.write_text(f"# {title}\n\n{content.strip()}\n", encoding="utf-8")


def render_project(ctx: ProjectContext, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)

    index_lines = [
        "# MIMO-AIGameDev 输出索引",
        "",
        f"项目名称：{ctx.project_name}",
        "",
        "## 文件列表",
    ]

    for agent_name, result in ctx.agent_outputs.items():
        filename = FILE_MAP.get(agent_name, f"{agent_name}.md")
        write_markdown(out_dir / filename, result.title, result.content)
        index_lines.append(f"- [{result.title}]({filename})")

    # 单独拆出 MVP scope，方便申请材料展示
    producer = ctx.agent_outputs.get("ProducerAgent")
    if producer:
        write_markdown(out_dir / "02_mvp_scope.md", "MVP 版本范围", extract_mvp(producer.content))
        index_lines.append("- [MVP 版本范围](02_mvp_scope.md)")

    write_markdown(out_dir / "05_core_scripts.md", "核心脚本说明", core_script_doc())
    index_lines.append("- [核心脚本说明](05_core_scripts.md)")

    write_markdown(out_dir / "12_next_actions.md", "下一步行动", next_actions_template())
    index_lines.append("- [下一步行动](12_next_actions.md)")

    (out_dir / "00_index.md").write_text("\n".join(index_lines) + "\n", encoding="utf-8")

    write_task_board(out_dir / "11_task_board.csv")
    write_token_usage(ctx.agent_outputs.values(), out_dir / "token_usage.csv")
    copy_unity_scripts(out_dir / "UnityScripts")


def extract_mvp(text: str) -> str:
    marker = "## 三、MVP 边界"
    if marker in text:
        return text[text.index(marker):].split("## 四、")[0].strip()
    return text


def core_script_doc() -> str:
    return """
## 脚本清单

| 脚本 | 作用 |
|---|---|
| PlayerController2D.cs | 玩家移动、跳跃、落地检测 |
| CameraFollow2D.cs | 摄像机跟随玩家 |
| EnemyPatrol2D.cs | 敌人左右巡逻 |
| CollectibleItem.cs | 收集物触发与计数 |
| GameManager.cs | 分数、生命、胜利状态管理 |

## 使用建议

先把所有脚本放到 `Assets/Scripts/`，确保 Unity Console 无编译错误，再逐个创建对象并挂载。
"""


def write_task_board(path: Path) -> None:
    rows = task_board_rows()
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def write_token_usage(results: Iterable[AgentResult], path: Path) -> None:
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["agent_name", "title", "estimated_input_tokens", "estimated_output_tokens", "estimated_total_tokens"],
        )
        writer.writeheader()
        for r in results:
            writer.writerow({
                "agent_name": r.agent_name,
                "title": r.title,
                "estimated_input_tokens": r.estimated_input_tokens,
                "estimated_output_tokens": r.estimated_output_tokens,
                "estimated_total_tokens": r.estimated_input_tokens + r.estimated_output_tokens,
            })


def copy_unity_scripts(target_dir: Path) -> None:
    source_dir = Path(__file__).parent / "unity_scripts"
    target_dir.mkdir(parents=True, exist_ok=True)
    for cs in source_dir.glob("*.cs"):
        shutil.copy2(cs, target_dir / cs.name)