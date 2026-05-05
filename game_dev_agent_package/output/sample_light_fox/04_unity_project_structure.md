# Unity工程结构与核心脚本

## Unity 开发方案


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

---
Agent 状态：已根据输入完成分析，并生成可执行方案。
