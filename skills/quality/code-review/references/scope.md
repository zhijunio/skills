# Git 评审范围与基线

## 确定目标

使用用户指定的仓库、工作区和路径。使用 `git rev-parse --verify --end-of-options "${revision}^{commit}"` 解析指定版本，并固定选定的基线和目标，用于比较、查阅上下文和引用行号。从仓库根目录执行示例命令，并使用经过验证的提交 ID 和仓库相对路径。

## 完整分支或标签

将引用固定到提交。附注标签应解析到其提交。若名称冲突，使用 `refs/heads/release` 或 `refs/tags/v1.4.0` 这样的完整引用。

```sh
git ls-tree -r --full-tree --name-only "$target_oid"
git show "${target_oid}:${path_in_repo}"
```

从该快照读取代码、项目指令和相关文件。用[全范围代码审计流程](repository-audit.md)跟踪覆盖情况。报告所审查的引用和提交 ID。

**场景示例：** 用户要求审计整个 `release` 分支或 `v2.4.0` 标签时，先将 `refs/heads/release` 或 `refs/tags/v2.4.0` 解析到提交，再从该提交清点和读取文件，并按[全范围代码审计流程](repository-audit.md)记录覆盖情况。这里审查的是引用指向的完整快照，不是它相对某个分支的差异。若用户要求审查 `feature/x` 相对 `main` 的改动，则计算唯一合并基点并比较基点到分支顶端。

## 工作区与暂存区

| 请求范围 | 基线 | 目标 |
| --- | --- | --- |
| 当前工作区或所有未提交改动 | `HEAD`；首次提交前使用空树 | 最终工作区内容，包括相关未跟踪文件 |
| 暂存改动或下一次提交 | `HEAD`；首次提交前使用空树 | 暂存区 |
| 未暂存改动 | 暂存区 | 工作区，包括用户要求纳入的未跟踪文件 |

```sh
git --no-optional-locks status --porcelain=v1 --branch --untracked-files=all
git rev-parse --verify --quiet 'HEAD^{commit}'

# 比较 HEAD 与工作区、HEAD 与暂存区，以及暂存区与工作区。
git --no-optional-locks diff --no-ext-diff --no-textconv "$head_oid" --
git --no-optional-locks diff --no-ext-diff --no-textconv --cached "$head_oid" --
git --no-optional-locks diff --no-ext-diff --no-textconv --

git ls-files --others --exclude-standard
git show ":${path_in_repo}"
```

- **工作区**：单独读取相关未跟踪文件。如果暂存改动后来在工作区被撤销，应评审磁盘上的最终净结果。用户要求分别评审两层时，分别比较 `HEAD` 到暂存区、暂存区到工作区，并标明问题所属层。
- **暂存区**：从暂存区读取改动文件、支持代码和防护措施。若文件通过 `git add -N` 加入，结合状态，并在支持时使用 `--ita-invisible-in-index` 区分意图添加和实际暂存内容。
- **首次提交前**：对已暂存新增文件运行不带提交参数的 `git diff --cached`。评审工作区时，将已有索引文件和相关未跟踪文件视为相对空树的新增文件。已暂存后又从磁盘删除的文件只属于暂存区快照。
- **冲突**：状态显示存在冲突时，检查 `git ls-files --unmerged`。这些路径没有 stage-0 索引条目。评审可用路径，并将未解决路径列为暂存快照的缺口。

## 提交、分支与拉取请求

| 请求范围 | 基线 | 目标 |
| --- | --- | --- |
| 普通提交 | 提交的父提交 | 指定提交 |
| 根提交 | 空树 | 指定提交 |
| 直接快照比较，例如 `A..B` | 左侧提交 | 右侧提交 |
| 分支改动或 `A...B` | 目标分支与主题分支提示的唯一合并基点 | 主题分支顶端提交 |
| 拉取请求 | 该拉取请求版本的平台比较基线 | 该版本的拉取请求顶端提交 |

```sh
git diff --no-ext-diff --no-textconv "$base_oid" "$target_oid" --
git diff-tree --root --no-commit-id -r -p --no-ext-diff --no-textconv "$target_oid" --
git merge-base --all "$destination_oid" "$topic_oid"
```

- **根提交和合并提交**：使用空树前确认提交对象没有父提交。浅克隆中缺少父提交时应记录为缺口。评审合并提交时，按用户指定的父提交比较；若评审合入目标分支后的结果，使用已确认的第一父提交。组合差异可能遗漏相对单个父提交的改动。比较方式不明确时，说明证据对应的父提交，并限定归因结论。
- **分支改动**：根据用户请求或项目上下文确定目标分支。若唯一线索是默认分支或跟踪分支，先验证。使用唯一合并基点。若基点不存在、不唯一或历史不完整导致结果不可靠，使用用户或平台确认的基线，或说明限制。
- **拉取请求**：使用平台提供的差异及对应的基线和顶端提交。重建差异时应与平台比较规则一致。目标分支顶端可能不同于实际基线。基于拉取请求顶端读取上下文。只有用户要求评审合并结果时，才使用合成合并提交。获取可用的遗漏路径；否则说明审计不完整。

## 验证快照与问题归因

- 文件被重命名时，在基线读取旧路径、在目标版本读取新路径。文件被删除时，引用基线中的旧路径和行号，并检查目标版本中剩余的调用方。未跟踪路径重新出现时，读取实际工作区内容。
- 针对选定快照验证问题。记录检查对应的版本。如果暂存区或工作区在评审中发生变化，重新检查受影响的问题。保留用户的工作区和索引状态。
- 若历史、基线或补丁部分内容不可用，继续评审能够取得的材料。区分当前状态问题与无法验证改动归因的问题。
- 报告基线和目标的实际提交 ID，或明确说明使用了索引、工作区或空树。指出影响结论的缺口。

Git 命令细节见 [git-diff](https://git-scm.com/docs/git-diff)、[gitrevisions](https://git-scm.com/docs/gitrevisions)、[git-ls-tree](https://git-scm.com/docs/git-ls-tree) 和 [git-merge-base](https://git-scm.com/docs/git-merge-base)。
