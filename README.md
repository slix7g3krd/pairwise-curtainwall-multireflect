# pairwise-curtainwall-multireflect

## 领域

游戏、图形与多媒体

## 主题

玻璃幕墙多重反射与楼层映射

## 说明

多层菲涅耳累加、世界高度重投影、探针代际同步。

初始状态下 `graphics/curtainwall.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
