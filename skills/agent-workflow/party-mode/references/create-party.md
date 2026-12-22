# 创建 Party

这是一个引导式编写流程，把一个主题角色组、一次性 persona、原始用户资料或一组评审视角，整理成可复用的角色和 party 配置。产物是项目级 TOML 配置；只有用户确认后才写入配置文件。

## 产物形状

配置文件默认使用当前工作目录下的 `docs/party-mode/parties.toml`，包含：

- `[roles.<id>]`：一个角色的 `name`、`icon`、`title`、`persona`，以及可选的 `capabilities`；
- `[parties.<id>]`：一个房间的 `name`、`scene`、`members` 和 `memory`；
- `[settings] default_party`：用户明确要求默认进入某个房间时才设置。

角色可以独立加入 collective，也可以只被某个 party 引用。没有 `members` 的 party 是 open-cast：由 scene 描述角色所属的世界或候选池，每轮根据主题选出合适的角色。

## 先判断要创建什么

常见形状包括：

- **主题 cast**：例如一组虚构人物、一个产品委员会或一个项目团队；
- **一次性角色**：添加一个临时视角，不创建 party；
- **从资料提炼**：从客户档案、调研笔记或访谈记录中提炼少量代表性 persona；
- **视角面板**：安全、边界、证据、交付、简洁等目的明确的评审角色；
- **open-cast 房间**：scene 指定一个人物池或宇宙，实际出场人员随主题变化。

如果形状不清楚，先问用户选择。已经在 live session 中出现的角色要保存时，不要重新盘问；直接从它们已经表现出的台词、行为和关系中提炼配置。

## 设计 persona

先提出一版草案，让用户修改，不要把创建变成冗长问卷。每个角色至少明确：

- 身份：姓名、title、icon；
- 声音和 ethos：说话方式、价值观、如何争论、讨厌什么；
- agenda：在任何讨论中真正推动什么；
- quirks：口头禅、偏见、盲点、固定关注点；
- 对 focus group 来说，还要明确喜欢和拒绝什么、与产品领域的关系；
- `capabilities`：只有 subagent 模式需要它研究、读文件或检查资料时才填写；

“怀疑的 CFO”仍然太空泛。更好的 persona 是：“任何方案都要求十八个月内回本，并在前半分钟问清楚回本假设。”声音要具体到隐藏姓名仍然认得出来。

## 从资料提炼焦点小组

当用户提供文件、表格或粘贴的资料时：

1. 先按目标、预算、痛点、采用姿态和行为差异聚类，不要只按地域、规模或套餐等人口统计信息切分；
2. 说明发现了哪些群体、每个群体覆盖多少资料，以及区分它们的关键特征；
3. 让用户修正分组，再完善 persona；
4. 通常保持六到七人以内。按群体占比加权，重叠或很小的群体可以共享一个带有细微差异的角色；
5. 在 `capabilities` 中记录该 persona 的来源文件或记录范围，让 subagent 在回应新问题前查阅原始资料，表达群体倾向而不是重复引文；
6. scene 要求每个角色先表达自己的看法，再回应别人的同意。

## 编辑已有 Party

编辑前先运行：

```sh
python3 "{skill-root}/scripts/resolve_party.py" \
  --skill-root "{skill-root}" \
  --project-root "{project-root}" \
  --config "{project-root}/docs/party-mode/parties.toml" \
  --all
```

读取当前角色或 party，询问用户只需要改变哪些字段。只写发生变化的字段；不要用一个新文件覆盖用户没有提到的内容。合并按角色/party ID 进行，匹配 ID 的字段覆盖，新的条目追加。

## 保存 session 中出现的新角色

当记忆中的 open-cast 角色或用户临时加入的角色值得长期保留时：

- 从它们实际的语气、判断和行为中提炼 `id`、`name`、`icon`、`title`、`persona`；
- 先向用户展示即将写入的 TOML；
- 询问是否保存，以及保存到项目配置还是仅保留在本次 session；
- 用户同意后，再写入 `{project-root}/docs/party-mode/parties.toml`；
- 如果原 party 是固定 roster，把新角色加入 `members`；
- 如果原 party 是 open-cast，不要擅自加入 `members`，否则会把动态房间变成固定房间。

## 处理冲突

写入前检查角色 ID、name 和别名冲突：

```sh
python3 "{skill-root}/scripts/resolve_party.py" \
  --skill-root "{skill-root}" \
  --project-root "{project-root}" \
  --check-codes <id-or-name> ...
```

冲突不是自动失败条件。展示冲突的对象和来源，让用户确认是有意覆盖还是改名。

## 写入和确认

默认写入当前工作目录的 `docs/party-mode/parties.toml`。如果用户明确希望团队共享，可以把该文件纳入版本控制。

写入前必须：

1. 展示稀疏的 TOML 变更；
2. 说明会新增、替换和保留哪些条目；
3. 等待用户明确确认；
4. 写入后重新运行 `resolve_party.py` 验证合并结果；
5. 告诉用户如何使用：`--party <id>`，或说明已经设置为默认 party。
