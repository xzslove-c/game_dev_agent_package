from __future__ import annotations

from typing import Dict


def project_name_from_idea(idea: str) -> str:
    if "狐狸" in idea:
        return "Light Fox Adventure"
    if "地牢" in idea:
        return "Dungeon Loop"
    if "赛博" in idea:
        return "Neon Puzzle Runner"
    return "MIMO Unity Game Demo"


UNITY_STRUCTURE = """
推荐 Unity 工程结构：

```text
Assets/
├── Scripts/
│   ├── Core/
│   ├── Player/
│   ├── Enemy/
│   ├── Items/
│   └── UI/
├── Prefabs/
│   ├── Player/
│   ├── Enemies/
│   ├── Items/
│   └── Environment/
├── Scenes/
│   ├── MainMenu.unity
│   ├── Level_01_Forest.unity
│   └── TestScene.unity
├── Sprites/
├── Audio/
├── Animations/
├── Materials/
├── ScriptableObjects/
└── UI/
```
"""


def producer_template(game_idea: str) -> str:
    return f"""
## 一、项目定位

游戏创意：{game_idea}

建议将项目定位为一个 **2D 横版动作冒险 MVP Demo**。第一阶段不要追求完整商业游戏，而是做出 5-10 分钟可玩的核心循环。

## 二、核心体验

玩家控制主角在一个小型关卡中完成探索、跳跃、躲避、收集、解锁终点的闭环。

## 三、MVP 边界

MVP 只保留：

1. 角色左右移动与跳跃
2. 一个可探索关卡
3. 2-3 种平台或障碍
4. 1 种敌人巡逻逻辑
5. 1 种收集物
6. 简单胜利条件
7. 基础 UI：收集数量、生命值、通关提示

## 四、风险控制

- 不做复杂联网功能
- 不做开放世界
- 不做复杂背包
- 不做复杂技能树
- 先使用占位图，后续再替换美术资源
"""


def game_design_template(game_idea: str) -> str:
    return f"""
## 核心玩法拆解

### 玩家操作

- A/D 或方向键：左右移动
- Space：跳跃
- E：互动
- Esc：暂停

### 游戏循环

探索地图 → 躲避敌人与障碍 → 收集关键物 → 解锁终点 → 进入下一关。

### 角色能力

- 基础移动
- 单段跳
- 后续版本可加入二段跳、冲刺、攀墙

### 敌人机制

MVP 只实现一种 `EnemyPatrol2D`：
- 在左右两个点之间巡逻
- 碰到玩家时扣血或重置位置
- 可通过跳跃躲避

### 收集机制

收集物命名为 `LightShard`：
- 玩家触碰后消失
- GameManager 计数
- 达到指定数量后开启终点

### 胜利条件

玩家收集全部 LightShard，并到达 EndGate，即显示通关提示。
"""


def unity_dev_template() -> str:
    return f"""
## Unity 开发方案

{UNITY_STRUCTURE}

## 核心脚本

| 脚本 | 挂载对象 | 功能 |
|---|---|---|
| PlayerController2D.cs | Player | 控制移动、跳跃、落地检测 |
| CameraFollow2D.cs | Main Camera | 摄像机跟随 |
| EnemyPatrol2D.cs | Enemy | 敌人左右巡逻 |
| CollectibleItem.cs | LightShard | 收集物逻辑 |
| GameManager.cs | GameManager | 分数、生命、胜利状态 |

## Unity 操作步骤

1. Unity Hub 新建 `2D Core` 项目。
2. 在 `Assets` 下创建 `Scripts/Player`、`Scripts/Enemy`、`Scripts/Core`、`Scripts/Items`。
3. 将生成的 C# 脚本复制到 `Assets/Scripts`。
4. 创建空物体 `GameManager`，挂载 `GameManager.cs`。
5. 创建 `Player`，添加 `Rigidbody2D`、`CapsuleCollider2D`、`PlayerController2D.cs`。
6. 创建 `Ground`，添加 `BoxCollider2D`，设置 Layer 为 `Ground`。
7. 创建 `Enemy`，添加 `Rigidbody2D`、`BoxCollider2D`、`EnemyPatrol2D.cs`。
8. 创建若干 `LightShard`，添加 `CircleCollider2D` 并勾选 `Is Trigger`，挂载 `CollectibleItem.cs`。
"""


def art_template(game_idea: str) -> str:
    return f"""
## 美术资源清单与 AI 绘图提示词

### 角色

**主角 Prompt：**
2D game character sprite, small glowing fox hero, side view, cute but brave, luminous tail, fantasy forest adventure, clean silhouette, game-ready sprite, transparent background

### 场景

**森林关卡 Prompt：**
2D side scrolling fantasy forest environment, abandoned ancient forest, glowing plants, broken stone platforms, soft blue and green lighting, layered parallax background, game asset style

### 敌人

**敌人 Prompt：**
2D side view small shadow creature enemy, simple readable silhouette, glowing eyes, suitable for platformer game, transparent background

### 收集物

**LightShard Prompt：**
glowing crystal shard collectible item, blue white light, fantasy game icon, transparent background, high readability, small prop asset

### UI

**UI Prompt：**
fantasy platformer game UI, health icon, crystal counter, clean minimal HUD, blue glowing style, transparent background
"""


def level_template() -> str:
    return """
## 关卡设计方案

### Level 01：苏醒森林

- 目标：教会玩家移动、跳跃、收集
- 结构：线性路径，少量平台
- 敌人：1 个巡逻敌人
- 收集物：3 个 LightShard
- 终点：收集 3 个后开启树门

### Level 02：断桥溪谷

- 目标：加入跳跃精度挑战
- 结构：断桥、移动平台、坑洞
- 敌人：2 个巡逻敌人
- 收集物：5 个 LightShard
- 机关：简单开关门

### Level 03：生命树根部

- 目标：整合移动、跳跃、敌人躲避、收集
- 结构：上下分层，轻度探索
- 敌人：3 个巡逻敌人
- 收集物：7 个 LightShard
- 终点：生命树核心
"""


def audio_template() -> str:
    return """
## 音效与音乐方案

| 资源名 | 类型 | 触发时机 | 风格 |
|---|---|---|---|
| bgm_forest_loop | BGM | 进入森林关卡 | 空灵、柔和、神秘 |
| sfx_jump | SFX | 玩家跳跃 | 短促、轻盈 |
| sfx_collect | SFX | 收集 LightShard | 清脆、发光感 |
| sfx_hit | SFX | 玩家受伤 | 低沉、短促 |
| sfx_gate_open | SFX | 终点开启 | 温暖、明亮 |
| sfx_win | SFX | 通关 | 上升音阶、奖励感 |
"""


def qa_template() -> str:
    return """
## 测试方案

### 功能测试

- 玩家能否左右移动
- 玩家能否跳跃
- 玩家是否只能在地面跳跃
- 摄像机是否正确跟随
- 敌人是否在指定范围巡逻
- 收集物是否能增加计数并消失
- 达成数量后是否触发通关

### 边界测试

- 玩家掉出地图后是否能重置
- 连续快速按跳跃是否产生异常
- 敌人速度为 0 时是否报错
- 收集物重复触发是否重复计数

### 验收标准

- 10 分钟内可以完整体验一关
- 无明显卡死
- 核心循环完整
- 所有脚本在 Unity Console 中无编译错误
"""


def roadmap_template() -> str:
    return """
## 版本迭代计划

### V0.1：可运行原型

- 完成玩家移动和跳跃
- 完成摄像机跟随
- 完成一个测试场景

### V0.2：核心循环

- 加入敌人巡逻
- 加入收集物
- 加入通关条件

### V0.3：内容扩展

- 加入 3 个关卡
- 加入基础 UI
- 加入音效和 BGM

### V1.0：可展示 Demo

- 完成主菜单
- 完成美术替换
- 完成测试与打包
"""


def next_actions_template() -> str:
    return """
## 下一步具体操作

1. 打开 Unity Hub。
2. 点击 `New Project`。
3. 选择 `2D Core` 模板。
4. 项目命名为 `MIMO_Game_Demo`。
5. 进入 Unity 后，在 `Assets` 中创建以下文件夹：
   - Scripts
   - Prefabs
   - Scenes
   - Sprites
   - Audio
   - Animations
   - UI
6. 把本工具输出的 `UnityScripts` 文件夹中的脚本复制到 `Assets/Scripts`。
7. 创建 `TestScene`。
8. 创建一个 Capsule 作为 Player，并挂载 `PlayerController2D`。
9. 创建一个 Cube/方块作为 Ground，并添加 `BoxCollider2D`。
10. 点击 Play 测试玩家移动和跳跃。
"""


def task_board_rows() -> list[dict]:
    return [
        {"任务": "创建 Unity 2D 项目", "负责人Agent": "UnityDevAgent", "优先级": "P0", "难度": "低", "依赖": "无", "完成标准": "项目可打开并运行空场景"},
        {"任务": "实现玩家移动跳跃", "负责人Agent": "UnityDevAgent", "优先级": "P0", "难度": "中", "依赖": "Unity项目", "完成标准": "Player 可左右移动和跳跃"},
        {"任务": "实现摄像机跟随", "负责人Agent": "UnityDevAgent", "优先级": "P1", "难度": "低", "依赖": "Player", "完成标准": "Camera 平滑跟随 Player"},
        {"任务": "设计第一关", "负责人Agent": "LevelDesignAgent", "优先级": "P0", "难度": "中", "依赖": "基础移动", "完成标准": "有起点、平台、收集物、终点"},
        {"任务": "生成主角占位美术", "负责人Agent": "ArtAgent", "优先级": "P1", "难度": "中", "依赖": "美术Prompt", "完成标准": "导入可用角色Sprite"},
        {"任务": "实现收集物", "负责人Agent": "UnityDevAgent", "优先级": "P0", "难度": "低", "依赖": "GameManager", "完成标准": "触碰后计数+1并消失"},
        {"任务": "实现敌人巡逻", "负责人Agent": "UnityDevAgent", "优先级": "P1", "难度": "中", "依赖": "Enemy Prefab", "完成标准": "敌人在两点之间移动"},
        {"任务": "执行MVP测试", "负责人Agent": "QAAgent", "优先级": "P0", "难度": "中", "依赖": "核心系统", "完成标准": "测试清单全部通过"},
    ]