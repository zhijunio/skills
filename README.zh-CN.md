# Agent Skills

[![Skills](https://img.shields.io/badge/skills-33-2563eb)](#技能)
[![Categories](https://img.shields.io/badge/categories-6-0891b2)](#分类)
[![README coverage](https://img.shields.io/badge/README%20coverage-33%2F33-16a34a)](#技能)
[![License](https://img.shields.io/github/license/zhijunio/skills)](LICENSE)

[English](README.md) · [简体中文](README.zh-CN.md)

[分类](#分类) · [快速开始](#快速开始) · [旧技能迁移](#旧技能迁移) · [72 个可选技能](optional/README.md)

默认目录有 33 个技能，分为 6 类。点击分类跳到技能列表，点击技能名查看用法和示例。

## 分类

| 分类 | 数量 | 用途 | 目录 |
| --- | ---: | --- | --- |
| [协作与规划](#agent-workflow) | 9 | 规划、研究、交接和代理协作。 | [`agent-workflow`](skills/agent-workflow/) |
| [代码质量](#quality) | 4 | 评审、调试、验证和重构。 | [`quality`](skills/quality/) |
| [后端开发](#backend) | 5 | Spring Boot、Testcontainers、AI SDK、MCP 服务和 Zod。 | [`backend`](skills/backend/) |
| [前端开发](#frontend) | 4 | React、Motion、Storybook 和 Tailwind CSS。 | [`frontend`](skills/frontend/) |
| [开发工具](#tooling) | 7 | Bun、持续集成、浏览器测试、构建、日期处理和依赖更新。 | [`tooling`](skills/tooling/) |
| [设计与内容](#design-content) | 4 | 界面设计、图像生成、文案和视觉分析。 | [`design-content`](skills/design-content/) |

## 快速开始

在仓库根目录运行。第一条列出默认技能，第二条安装 `loop`。把 `loop` 换成你需要的技能名即可。

```bash
bunx skills add . --list
bunx skills add . --skill loop
```

[按场景使用](#按场景使用) · [更多安装方式](#使用-skillssh-安装)

## 按场景使用

用 Bun 在本仓库运行下列命令。[场景配置](scenarios.yaml) 决定候选技能。查询只列出路径，不会加载全部正文。

```sh
bun run resolve auto --project ../my-app
bun run resolve auto review --project ../my-app
bun run resolve spring-boot-4 debug
bun run resolve skill:debug
bun run resolve skill:redis
bun run activate frontend --project ../my-app
bun run restore --project ../my-app
bun run import
bun run check
bun run sync architect
bun run doctor
```

- `auto` 只检查目标模块。未匹配技术栈或仅识别出普通 Java 项目时，默认不推荐技能。空结果会阻止 `activate` 改动链接。
- 在技术栈后追加任务。比如 `spring-boot-4 review` 返回 `spring-boot` 和 `code-review`。单独查询 `research`、`brainstorm` 或 `technical-design` 只返回对应技能。
- React 项目优先返回 `react`。改进页面时追加 `frontend`，独立原型单独查询 `prototype`。跨模块时分别查询，或用 `fullstack` 查看界面、方案和浏览器测试技能。
- `resolve` 同时查询默认目录和可选目录。移动技能后，按名称和场景查询的方式不变。
- `backend` 和 `database` 是 TypeScript 候选组。按需查询具体技能，例如 `skill:redis`。
- `import`、`sync`、`activate`、`restore` 默认预览。在命令末尾加 `--apply` 才执行。
- 临时查询用 `resolve`。`activate` 会替换项目 `.agents/skills/` 中由脚本管理的整组链接。先预览 `selected` 和 `changes`，未选中的旧链接会撤下。`restore` 撤下全部托管链接。切换后新开会话。
- `import` 读取 `~/.agents/skills/` 和安装记录。外部副本在 `.library/skills/`，来源在 `.library/registry.json`。同名外部技能用 `external:design` 这样的标识查询。
- `check` 访问 GitHub。`sync` 只替换与基线一致的上游副本。省略技能名会检查全部来源。旧版本保存在 `.library/history/`。
- 自维护技能在原目录修改。应用管理的技能只登记位置。运行 `bun run validate` 检查目录和文档，运行 `bun run doctor` 检查本机场景。

### 外部技能备份与恢复

运行 `bun run backup` 预览，再运行 `bun run backup --apply`。把输出的 `path` 对应的整个目录复制到私人备份位置。Git 不跟踪 `.library/history/`。

- `manifest.json` 记录已知来源、版本、同步基线和校验值。上游副本在 `upstream/`，分支和本地改动在 `protected/`。
- 备份不含应用管理的技能、项目链接或旧版本。自维护的仓库和 Brain 笔记需另行保存。
- 在新工作区运行 `bun run recover /path/to/backup` 离线校验可信备份。确认后追加 `--apply`。已有 `.library/registry.json` 或 `.library/skills/` 时会停止。
- 恢复后运行 `bun run doctor`。按需使用 `import` 登记本机应用技能。`restore` 仅用于撤下链接。

## 技能

### agent-workflow

| 技能 | 用途 |
| --- | --- |
| [`agents-md`](skills/agent-workflow/agents-md/README.md) | 创建、评审或执行 AGENTS.md，包含命令、边界、ASD-STE100 沟通规则和以 E2E 或集成为先的测试规则。 |
| [`brainstorm`](skills/agent-workflow/brainstorm/README.md) | 探索想法、比较方案、按要求质疑草稿、分轮访谈或主持圆桌讨论。 |
| [`git-ship`](skills/agent-workflow/git-ship/README.md) | 显式调用，拟定消息、在本地提交或按指定范围推送、创建 PR 和合并。 |
| [`handoff`](skills/agent-workflow/handoff/README.md) | 生成或接收代理间交接信息，让另一个会话可以继续工作。 |
| [`research`](skills/agent-workflow/research/README.md) | 快速查证、深度研究、追踪代码与 Git 历史，或更新已有报告。 |
| [`self-improve`](skills/agent-workflow/self-improve/README.md) | 一次性设置 AGENTS.md 规则、永久 Bun 脚本、运行手册和有限范围的质量改进。 |
| [`subagents`](skills/agent-workflow/subagents/README.md) | 将复杂工作拆分为安全且互不重叠的任务，并协调子代理结果。 |
| [`technical-design`](skills/agent-workflow/technical-design/README.md) | 设计或评审技术方案，在实施前复核接口、数据模型、迁移和验证方法。 |
| [`ultraplan`](skills/agent-workflow/ultraplan/README.md) | 在对话中规划、编码前起草 PR 说明，或按需保存分阶段计划。 |

[返回分类](#分类)

### quality

| 技能 | 用途 |
| --- | --- |
| [`code-review`](skills/quality/code-review/README.md) | 评审代码、回归风险和测试价值，核实实际结果，支持深度审查和独立复核。 |
| [`debug`](skills/quality/debug/README.md) | 复现、缩小、排序假设、证明根因、修复根因、添加回归检查，并查找同类问题。 |
| [`loop`](skills/quality/loop/README.md) | 循环实现、评审与修复，或按可验证的标准逐轮改进已有成果。 |
| [`unsmell`](skills/quality/unsmell/README.md) | 清理代码、合并重复规则、梳理依赖、规划文件调整，或按要求检查和移除旧路径。 |

[返回分类](#分类)

### backend

| 技能 | 用途 |
| --- | --- |
| [`ai-sdk`](skills/backend/ai-sdk/README.md) | 使用 Vercel AI SDK 7 TypeScript，覆盖 Core、UI、代理、工具搜索、批处理、评估、Gateway、多模态和 v5 到 v7 迁移。 |
| [`mcp-server`](skills/backend/mcp-server/README.md) | 使用官方 SDK v2 构建 TypeScript MCP 服务器，覆盖工具、认证、传输、Bun、Workers、测试和 v1 迁移。 |
| [`spring-boot`](skills/backend/spring-boot/README.md) | 使用 Java 21 及以上版本开发、调试和迁移 Spring Boot 4 应用。 |
| [`testcontainers`](skills/backend/testcontainers/README.md) | 使用 Testcontainers 构建、评审、调试、配置或规划依赖真实 Docker 的集成测试。 |
| [`zod`](skills/backend/zod/README.md) | 使用 Zod 4.6 构建、评审、调试、迁移或规划验证和 Schema 代码。 |

[返回分类](#分类)

### frontend

| 技能 | 用途 |
| --- | --- |
| [`motion`](skills/frontend/motion/README.md) | 使用 Motion for React 13.5，覆盖组件、AnimatePresence、布局、手势、滚动、无障碍和性能。 |
| [`react`](skills/frontend/react/README.md) | 开发、调试、迁移或评审 React 19.3 应用，检查组件边界和状态归属。 |
| [`storybook`](skills/frontend/storybook/README.md) | 使用 Storybook 10.6 构建、评审、调试、配置、迁移或规划 UI 工作台。 |
| [`tailwind`](skills/frontend/tailwind/README.md) | 构建、评审、调试、配置或迁移 Tailwind CSS v4.3 项目。 |

[返回分类](#分类)

### tooling

| 技能 | 用途 |
| --- | --- |
| [`bun`](skills/tooling/bun/README.md) | 使用 Bun 1.4 运行时、包管理器、测试运行器、打包器、bunfig 和 Node 兼容功能。 |
| [`date-fns`](skills/tooling/date-fns/README.md) | 使用 date-fns v4 处理日期时间，并覆盖 `@date-fns/tz` 和 `@date-fns/utc`。 |
| [`github-actions`](skills/tooling/github-actions/README.md) | 为 Bun、TypeScript 和 Turborepo 配置 GitHub Actions CI/CD，覆盖缓存、质量门禁、OIDC、SHA 固定和发布。 |
| [`playwright`](skills/tooling/playwright/README.md) | 使用 Playwright 1.63 构建、评审、调试、配置或规划浏览器自动化和 E2E 测试。 |
| [`upgrade-deps`](skills/tooling/upgrade-deps/README.md) | 在验证过的依赖组中安全升级 JavaScript 或 TypeScript 依赖，覆盖基线、安全、发布年龄和回滚。 |
| [`vite`](skills/tooling/vite/README.md) | 使用 Vite 8.3，覆盖配置、Rolldown、Oxc 构建、插件、SSR 和 v7 到 v8 迁移。 |
| [`vitest`](skills/tooling/vitest/README.md) | 使用 Vitest 5，处理 Mock、覆盖率、浏览器测试和迁移，按需规划测试架构。 |

[返回分类](#分类)

### design-content

| 技能 | 用途 |
| --- | --- |
| [`codex-image-gen`](skills/design-content/codex-image-gen/README.md) | 使用 Codex CLI 内置图像工具生成或编辑图像，包括透明背景 PNG 和背景移除。 |
| [`copywriting`](skills/design-content/copywriting/README.md) | 为网站、应用和文档撰写简洁文案，并对技术文本使用 STE 规则。 |
| [`design`](skills/design-content/design/README.md) | 设计 shadcn/ui 网站，评审可用性、比较方案或改进现有界面交互。 |
| [`learn-ui`](skills/design-content/learn-ui/README.md) | 分析参考界面的布局、状态和交互，或逐帧测量动效时序和曲线。 |

[返回分类](#分类)

## 旧技能迁移

请在提示词和 `--skill` 参数中使用新名称。旧名称不再作为别名提供。
如已安装旧技能，请安装对应的新技能，并更新保存的提示词。
评审默认只读。如需同时修复，请明确说明。

移至 `optional/` 的技能保留原名。安装时使用 `bunx skills add ./optional --skill <名称>`。如有直接引用或本地链接，请将 `skills/<分类>/<名称>` 改为 `optional/<分类>/<名称>`。

<details>
<summary>查看 33 个旧名称的替代入口和 3 个已移除的入口</summary>

| 旧名称 | 安装时使用的名称 | 调用示例 |
| --- | --- | --- |
| forge-idea | `brainstorm` | `$brainstorm 检验这个想法的关键假设。` |
| grilling | `brainstorm` | `$brainstorm 分轮访谈我，每题给一个建议。` |
| deep-recon | `research` | `$research 开展深度研究并核实证据。` |
| supa-review | `code-review` | `$code-review 深度审查当前改动。` |
| fresh-eyes | `code-review` | `$code-review 请未参与实现的评审者独立复核。` |
| deduplicate | `unsmell` | `$unsmell 只合并重复的业务规则。` |
| untangle | `unsmell` | `$unsmell 梳理依赖并处理循环导入。` |
| simplify-layout | `unsmell` | `$unsmell 给出简化文件和目录名称的方案。` |
| create-durable-plan | `ultraplan` | `$ultraplan 在 plans/ 下保存持久计划包。` |
| party-mode | `brainstorm` | `$brainstorm 组织多角色圆桌讨论这个提案。` |
| what-would-break | `code-review` | `$code-review 逐项检查本次改动可能造成的回归。` |
| are-you-sure | `technical-design` | `$technical-design 实施前再质疑一次这个 API 设计。` |
| iterate | `loop` | `$loop 迭代改进这份草稿，最多三轮。` |
| git-commit | `git-ship` | `$git-ship 核对暂存内容，确认后只在本地提交。` |
| setup-project-md | `setup-product-docs` | `$setup-product-docs 根据仓库和简介创建 PROJECT.md。` |
| setup-icp-md | `setup-product-docs` | `$setup-product-docs 起草目标客户画像 ICP.md。` |
| setup-competitors-md | `setup-product-docs` | `$setup-product-docs 在 COMPETITORS.md 中比较竞品和替代方案。` |
| setup-copywriting-md | `setup-product-docs` | `$setup-product-docs 在 COPYWRITING.md 中记录文案风格。` |
| enforce-mantine-hooks | `mantine-hooks` | `$mantine-hooks 评估哪些自定义 Hook 可以安全替换。` |
| learn-motion | `learn-ui` | `$learn-ui 逐帧测量这段过渡动画。` |
| explain-like-pr | `ultraplan` | `$ultraplan 编码前先起草 PR 说明。` |
| react-boundaries | `react` | `$react 评审组件边界和状态归属。` |
| elysia-architecture | `elysia` | `$elysia 评审 Elysia 模块架构。` |
| vitest-architecture | `vitest` | `$vitest 规划 Vitest 测试架构。` |
| turborepo-architecture | `turborepo` | `$turborepo 评审工作区架构和包边界。` |
| tanstack-start-architecture | `tanstack-start` | `$tanstack-start 评审路由与模块架构。` |
| reorganize | `unsmell` | `$unsmell 给出这个模块的文件拆分方案。` |
| design-engineer | `design` | `$design 比较结账流程的改进方案。` |
| draft-critique | `brainstorm` | `$brainstorm 对这份草稿做草稿质疑，逐项给出修订建议。` |
| kill-legacy | `unsmell` | `$unsmell 只检查旧回退路径，列出仍在使用的调用方。` |
| high-signal-tests | `code-review` | `$code-review 审查单元测试的价值，只报告建议。` |
| prove-it | `code-review` | `$code-review 核实这项修复并给出证据。` |
| zhijun-spring-boot | `spring-boot` | `$spring-boot 检查订单接口的参数校验。` |

以下三个旧入口没有替代名称。请从安装清单和已保存的提示词中移除这些名称。

- `grok` 的模型选择由编辑器设置管理。
- `plain-language` 的写作要求已包含在本仓库的 `AGENTS.md` 中。
- `improve-prompt` 的提示词改写可以直接在对话中提出。

只需消息草稿时用 `$git-ship 只拟消息`。本地提交后默认停止，不会自动推送。

</details>

## 使用 skills.sh 安装

```bash
bunx skills add .
bunx skills add zhijunio/skills --list
bunx skills add zhijunio/skills --skill loop
bunx skills add zhijunio/skills --skill loop --skill ultraplan
bunx skills add zhijunio/skills --skill '*'
```

- 使用 `--global` 安装到全局目录。
- 使用 `--agent <name>` 指定目标代理，例如 `codex` 或 `claude-code`。
- 使用 `--copy` 复制文件，不创建符号链接。
- 使用 `--yes` 跳过确认。
- 使用 `--all` 为所有支持的代理安装所选目录中的全部技能。

示例：

```bash
bunx skills add zhijunio/skills --skill motion --agent codex --global
```

## 技能约定

- 技能目录名使用小写字母、数字和连字符。
- `SKILL.md` 的 frontmatter 包含 `name` 和 `description`。描述最多 1024 个字符。
- 仅在用户明确要求架构工作时加载专项架构指南。
- `description` 说明技能作用和触发场景。详细的 API 清单放在正文或参考文件中。
- 详细指令放在 `references/`，并从 `SKILL.md` 链接。
- 只有技能实际使用时，才添加 `scripts/` 或 `assets/`。
- 命令示例优先使用 `bun` 或 `bunx`。
- 每个技能目录中的 `README.md` 是中文使用说明。
- 技能之间保持隔离，不在技能目录中依赖其他技能。

## 许可证

[MIT](LICENSE)

## 参考来源

部分技能参考或改编自以下开源项目。具体范围以对应技能的 `SKILL.md` 或 `LICENSE` 为准。

| 来源 | 在本项目中的参考范围 |
| --- | --- |
| [DobroslavRadosavljevic/skills](https://github.com/DobroslavRadosavljevic/skills) | 技能打包、目录组织和通用代理工作流。 |
| [aileron-tech/design-doc](https://github.com/aileron-tech/design-doc) | `technical-design` 的设计、评审和验证流程。 |
| [bmad-code-org/bmad-method](https://github.com/bmad-code-org/bmad-method) | 部分工作流技能使用的产品发现和创意压力测试方法。 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | `brainstorm` 中的决策访谈方法。 |
| [piomin/claude-ai-spring-boot](https://github.com/piomin/claude-ai-spring-boot) | `spring-boot` 的部分内容，详见[许可说明](skills/backend/spring-boot/LICENSE)。 |
