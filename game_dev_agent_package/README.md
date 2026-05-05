# MIMO-AIGameDev：多智能体自动化游戏开发 Agent 原型

这是一个可直接运行的 **MIMO 多智能体游戏开发 Agent 原型代码包**。  
它可以根据一个游戏创意，自动生成：

- 项目概述
- MVP 版本范围
- 核心玩法拆解
- Unity 工程结构
- C# 核心脚本
- 美术资源提示词
- 关卡设计方案
- 音效与音乐方案
- 测试方案
- 版本迭代计划
- 任务看板
- Token 消耗模拟记录

默认使用 `mock` 模式，不需要 API Key，也可以跑通完整流程。  
如果你配置了 `OPENAI_API_KEY`，可以切换为 `openai` 模式，让每个 Agent 调用真实模型生成内容。

---

## 1. 安装

```bash
cd mimo_game_dev_agent_package
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install -e .
```

如果只想使用 mock 模式，不需要额外配置。

---

## 2. 快速运行

```bash
mimo-game-dev "做一款类似奥日风格的2D横版动作冒险游戏，主角是一只会发光的小狐狸，要探索废弃森林并恢复生命之树"
```

运行后会在 `output/run_xxxxxx/` 下生成完整项目文档和 Unity 脚本。

也可以指定输出目录：

```bash
mimo-game-dev "做一款2D像素风 Roguelike 地牢游戏" --out output/my_game
```

---

## 3. 使用真实 OpenAI 模型，可选

创建 `.env` 或设置环境变量：

```bash
OPENAI_API_KEY=你的Key
OPENAI_MODEL=gpt-5.5
```

运行：

```bash
mimo-game-dev "做一款赛博朋克风格的解谜平台跳跃游戏" --provider openai --model gpt-5.5
```

没有 API Key 时，请使用默认 mock 模式。

---

## 4. 输出目录说明

每次运行会生成：

```text
output/run_xxxxxx/
├── 00_index.md
├── 01_project_overview.md
├── 02_mvp_scope.md
├── 03_core_gameplay.md
├── 04_unity_project_structure.md
├── 05_core_scripts.md
├── 06_art_prompts.md
├── 07_level_design.md
├── 08_audio_plan.md
├── 09_test_plan.md
├── 10_roadmap.md
├── 11_task_board.csv
├── 12_next_actions.md
├── token_usage.csv
└── UnityScripts/
    ├── PlayerController2D.cs
    ├── CameraFollow2D.cs
    ├── EnemyPatrol2D.cs
    ├── CollectibleItem.cs
    └── GameManager.cs
```

---

## 5. Unity 使用方式

1. 打开 Unity Hub，创建一个 2D Core 项目。
2. 在 `Assets` 下创建文件夹：
   - `Scripts`
   - `Prefabs`
   - `Scenes`
   - `Sprites`
   - `Audio`
   - `Animations`
   - `UI`
3. 将输出目录中的 `UnityScripts/*.cs` 复制到 Unity 的 `Assets/Scripts/`。
4. 创建一个 Player 对象，添加：
   - `Rigidbody2D`
   - `CapsuleCollider2D`
   - `PlayerController2D`
5. 创建 Camera，添加 `CameraFollow2D`，把 Player 拖到 Target。
6. 创建 Enemy 对象，添加：
   - `Rigidbody2D`
   - `BoxCollider2D`
   - `EnemyPatrol2D`
7. 创建 GameManager 空物体，添加 `GameManager`。
8. 点击 Play 测试移动、跳跃、收集和敌人巡逻。

---

## 6. 架构说明

系统内置 8 个 Agent：

| Agent | 职责 |
|---|---|
| ProducerAgent | 项目目标、版本规划、整体协调 |
| GameDesignAgent | 核心玩法、机制、数值、玩家反馈 |
| UnityDevAgent | Unity 工程结构、C# 脚本、挂载说明 |
| ArtAgent | 美术资源清单和 AI 绘图提示词 |
| LevelDesignAgent | 关卡结构、路径、机关、敌人分布 |
| AudioAgent | BGM、SFX、触发时机 |
| QAAgent | 测试用例、Bug 排查、验收标准 |
| DocAgent | 文档整理、任务看板、下一步行动 |

---

## 7. 适合用于申请材料的描述

本项目是一个面向独立游戏团队、高校游戏开发团队和小型工作室的 MIMO 多智能体自动化游戏开发系统。系统能够根据游戏创意自动完成玩法拆解、Unity 工程设计、C# 代码生成、美术资源规划、关卡设计、测试验证和版本文档沉淀。由于游戏开发过程涉及大量策划、代码、资源描述、测试报告和多轮迭代，本项目具备稳定的高频 Token 消耗能力，可作为百万亿 Token 项目的可落地场景原型。