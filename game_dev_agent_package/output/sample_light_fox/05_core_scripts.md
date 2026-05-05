# 核心脚本说明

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
