# 选择质疑方法

方法库有六个方向。核心层 `core` 适合优先挑选，补充层 `more` 扩充候选，并支持按名点用。每种方法都有编号、方向、名称、说明、产出格式、层级和可选别名。将完整的产出格式引用到审读简报里。

| 参数值 | 适用方向 |
| --- | --- |
| `wrong` | 找出错在哪里，如边界情况、失效模式或前后矛盾 |
| `missing` | 找出缺了什么，如遗漏的干系人、假设或二阶影响 |
| `premise` | 质疑问题、前提或备选方案 |
| `simplify` | 拿掉多余内容，或按实际读者重新表述 |
| `future` | 在失败、变化或长期结果下推演方案 |
| `other-side` | 从反方、对手或外部评审者视角审视 |
| `custom` | 为未指定方向的补充方法保留 |

## 按需查询

在技能目录之外也可运行。将 `<技能目录>` 替换为含有 `SKILL.md` 的 `brainstorm/` 目录。

```sh
python3 "<技能目录>/scripts/pick_methods.py" directions
python3 "<技能目录>/scripts/pick_methods.py" list --tier core
python3 "<技能目录>/scripts/pick_methods.py" list --tier more --direction future
python3 "<技能目录>/scripts/pick_methods.py" show "事前验尸" "Assumption Audit" 15
python3 "<技能目录>/scripts/pick_methods.py" random --tier core --spread -n 3
```

- `list` 返回简短目录。默认先读 `core`，需要另一方向或意外视角时再读 `more`。用户明确要看全部方法时用 `list --all`。
- `show` 可一次查多个中文名、英文名、历史别名或编号，两个层级均可直接查询。
- `random` 支持按层级、方向限定候选。用 `--spread` 优先抽取不同方向，用可重复的 `--exclude` 避开已运行或已展示的方法。
- 需要机器可读字段时，在子命令之前加 `--json`。要换用英文目录或自己的 CSV，在子命令之前加 `--file "<CSV 路径>"`。
- 需要临时补充或覆盖方法时，在子命令之前加 `--extra`，传 JSON 数组、JSON 文件路径或 `-`（标准输入）。覆盖已有方法时按名称或别名匹配，并保留原编号、正式名称、别名、方向和层级；只有明确提供的方向或层级才会替换原值。
- 目录为 [中文版](../assets/methods.csv) 和 [英文原版](../assets/methods.en.csv)。没有命令行时可直接读相关行，以原有字段构造简报。

## 多角色方法

利益相关者视角、专家小组、德尔菲法以及其他明确要求分角色审读的方法，应为每个角色单独准备简报。根据对象选取实际相关的角色，给出其职责或熟悉领域。用户或调用方提供了角色背景时优先采用。角色之间各自观察，主持者在合并时才比较意见。模拟的用户反应或专家判断用作找问题的线索，事实判断以已有证据为依据。
