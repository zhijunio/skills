# Agent Skills

[![Skills](https://img.shields.io/badge/skills-111-2563eb)](#技能)
[![Categories](https://img.shields.io/badge/categories-10-0891b2)](#分类)
[![README coverage](https://img.shields.io/badge/README%20coverage-111%2F111-16a34a)](#技能)
[![License](https://img.shields.io/github/license/zhijunio/skills)](LICENSE)

[English](README.md) | [简体中文](README.zh-CN.md)

这是一个按分类组织的 Agent 技能集合。默认文档语言为英文。每个技能都包含一个中文 README，用于说明技能作用、适用场景、使用方法和示例。

当前包含 111 个技能，分为 10 个分类。技能目录使用 `skills/<category>/<skill-name>/`，每个技能以 `SKILL.md` 作为入口。

## 快速开始

查看本地技能列表：

```bash
bunx skills add . --list
```

安装一个技能：

```bash
bunx skills add . --skill <skill-name>
```

从 GitHub 安装技能：

```bash
bunx skills add zhijunio/skills --skill <skill-name>
```

先阅读 `skills/<category>/<skill-name>/README.md`，再阅读 `SKILL.md` 获取完整的代理指令。

## 分类

| 分类 | 内容 |
| --- | --- |
| `agent-workflow` | 计划、研究、交接、提示词和代理协作。 |
| `quality` | 调试、评审、测试、重构和可维护性。 |
| `frontend` | React、UI 组件、样式、状态、无障碍和交互。 |
| `tanstack` | TanStack Start、Router、Query、DB、Form、Table 和相关工具。 |
| `backend` | API、认证、数据库、队列、基础设施、可观测性和 Schema。 |
| `tooling` | 运行时、打包、Lint、格式化、CI、测试和依赖工具。 |
| `web-data` | 爬虫、HTTP、Feed、URL 解析、SEO 和 Web 元数据。 |
| `ai-media` | AI SDK、图像、音频、视频、游戏、3D 和可视化。 |
| `design-content` | 设计系统、UI 研究、动效、文案和语言质量。 |
| `product` | 文档站点、项目设置、ICP、竞品和商业化。 |

## 技能

以下技能与英文 README 一一对应。每个技能的详细中文说明位于 `skills/<category>/<skill-name>/README.md`。

| 技能 | 用途 |
| --- | --- |
| `agents-md` | 创建、评审或执行 AGENTS.md，包含命令、边界、ASD-STE100 沟通规则和以 E2E 或集成为先的测试规则。 |
| `ai-sdk` | 使用 Vercel AI SDK 7 TypeScript，覆盖 Core、UI、代理、工具搜索、批处理、评估、Gateway、多模态和 v5 到 v7 迁移。 |
| `base-ui` | 使用 Base UI 1.8 原语构建、评审、迁移或调试 React UI。 |
| `better-auth` | 使用 better-auth 1.7 构建 TypeScript 认证，覆盖官方插件、适配器和安全问题。 |
| `blume` | 使用 Astro 构建 Blume 2.2 Markdown 文档站点，覆盖配置、MDX、导航、搜索、llms.txt、MCP、API 文档、国际化、CLI、部署和升级。 |
| `brainstorm` | 澄清需求、检验想法、比较方案、分轮访谈或主持多角色圆桌讨论。 |
| `bullmq` | 构建、评审、调试、运行或迁移 BullMQ 6 Redis 与 PostgreSQL 任务队列。 |
| `bun` | 使用 Bun 1.4 运行时、包管理器、测试运行器、打包器、bunfig 和 Node 兼容功能。 |
| `clickhouse` | 使用 TypeScript 和 `@clickhouse/client` 构建 ClickHouse OLAP 数据系统，覆盖 MergeTree 和 Cloud。 |
| `clone-to-temp` | 将仓库和数据集只读拉取到被忽略的 `.temp/` 目录，不运行或安装其中内容。 |
| `code-review` | 评审代码变更或仓库，核实回归风险，支持深度审查和独立复核。 |
| `codex-image-gen` | 使用 Codex CLI 内置图像工具生成或编辑图像，包括透明背景 PNG 和背景移除。 |
| `compound-ui` | 将 React UI 构建或重构为 shadcn 风格的复合组件。 |
| `copywriting` | 为网站、应用和文档撰写简洁文案，并对技术文本使用 STE 规则。 |
| `crawlee` | 构建、扩展和部署 Crawlee 3.18 爬虫，覆盖爬虫选择、路由、存储、会话、代理、反拦截、Docker、Apify 和 v4 迁移。 |
| `d3` | 使用 D3.js 构建可视化，覆盖比例尺、图形、选择器、布局、地理数据和 React 集成。 |
| `data-for-seo` | 使用 DataForSEO MCP 获取排名、关键词、SERP、竞品、反向链接和 AI 搜索数据，并检查成本和大响应。 |
| `date-fns` | 使用 date-fns v4 处理日期时间，并覆盖 `@date-fns/tz` 和 `@date-fns/utc`。 |
| `debug` | 复现、缩小、排序假设、证明根因、修复根因、添加回归检查，并查找同类问题。 |
| `decimal-js` | 使用 decimal.js v10 进行任意精度数学运算、金额计算和舍入。 |
| `design` | 设计 shadcn/ui 网站，评审可用性、比较方案或改进现有界面交互。 |
| `drizzle-orm` | 使用 Drizzle ORM 1.0 RC，覆盖 Schema、RQBv2、Kit、Seed、验证器和 Effect 驱动。 |
| `draft-critique` | 显式调用 `$draft-critique`，从不同视角审读草稿、设计、计划或决策，提出可逐项采纳的修订。 |
| `effect` | 在应用中统一使用 Effect 4.x，保持框架适配层精简，并覆盖 RC 到 4.0 迁移。 |
| `elevenlabs` | 使用 ElevenLabs 产品，覆盖 TTS、对话、Scribe STT、声音、音乐、音效、配音、Speech Engine、ElevenAgents、SDK、CLI 和 MCP。 |
| `elysia` | 构建、测试和部署 Elysia 1.4 应用，规划 2 beta 迁移或评审模块架构。 |
| `evlog` | 构建、评审、调试、配置或迁移 evlog 2.29 宽事件 TypeScript 日志。 |
| `feedsmith` | 使用 Feedsmith 3.0.x 解析和生成 TypeScript 的 RSS、Atom、RDF、JSON Feed 和 OPML。 |
| `fxembed` | 使用 FxEmbed API v2 读取公开的 X、Twitter 和 Bluesky 帖子、线程、媒体及用户资料。 |
| `github-actions` | 为 Bun、TypeScript 和 Turborepo 配置 GitHub Actions CI/CD，覆盖缓存、质量门禁、OIDC、SHA 固定和发布。 |
| `git-ship` | 显式调用，拟定消息、在本地提交或按指定范围推送、创建 PR 和合并。 |
| `grok` | 仅用于 Cursor IDE，将模型固定为 Grok 4.7。在 Codex 中跳过。 |
| `handoff` | 生成或接收代理间交接信息，让另一个会话可以继续工作。 |
| `heyapi` | 使用 Hey API 将 OpenAPI 转换为 TypeScript SDK、验证器和 Query 插件。 |
| `high-signal-tests` | 清理低价值单元测试，优先使用已有 E2E 和集成测试，并先记录失败模式。 |
| `hugeicons` | 使用 Hugeicons React 和图标包，覆盖查找、渲染、无障碍、Pro 注册表和旧包迁移。 |
| `impit` | 使用 Apify Impit 处理带浏览器仿真的 HTTP，覆盖 Node、Python 和 Rust。 |
| `improve-prompt` | 将粗略请求改写为清晰、适度和可执行的提示词，但不执行请求内容。 |
| `intlayer` | 在 TanStack Start React 应用中构建、评审、配置或调试 Intlayer 9.6 国际化。 |
| `ipaddr-js` | 使用 ipaddr.js v2 解析 IPv4 与 IPv6，覆盖 CIDR、范围分类、SSRF 防护和代理白名单。 |
| `is-bot` | 使用 isbot v5 根据 User-Agent 检测自我标识的机器人、爬虫和蜘蛛。 |
| `jsdoc` | 为复杂或非直观的 TypeScript 编写有目的的 JSDoc，不重复类型或叙述简单代码。 |
| `kafka` | 从 TypeScript 使用 Apache Kafka，覆盖 `@platformatic/kafka`、主题和消息交付语义。 |
| `kill-legacy` | 移除遗留、弃用、兼容垫片和回退代码路径。 |
| `knip` | 配置和执行 Knip 6.40，查找未使用代码、依赖、文件和循环依赖，并设置 CI 门禁。 |
| `learn-ui` | 分析参考界面的布局、状态和交互，或逐帧测量动效时序和曲线。 |
| `legend-state` | 构建、评审、迁移和调试 Legend-State v3 的可观察状态、React、持久化和同步系统。 |
| `loop` | 循环实现、评审与修复，或按可验证的标准逐轮改进已有成果。 |
| `mantine-hooks` | 使用 `@mantine/hooks`，检查或替换自定义 Hook。 |
| `mcp-server` | 使用官方 SDK v2 构建 TypeScript MCP 服务器，覆盖工具、认证、传输、Bun、Workers、测试和 v1 迁移。 |
| `mediabunny` | 使用 Mediabunny 1.61 读取、写入、转换、录制媒体和 HLS，并覆盖 `@mediabunny/*` 扩展。 |
| `mobbin` | 在设计前使用 Mobbin MCP 获取真实已发布应用的 UI 和 UX 参考。 |
| `motion` | 使用 Motion for React 13.5，覆盖组件、AnimatePresence、布局、手势、滚动、无障碍和性能。 |
| `nitro` | 使用 Nitro v3 构建服务器，覆盖文件路由、路由规则、Vite 插件、存储和部署预设。 |
| `oxfmt` | 使用 Oxfmt 0.71，覆盖配置、Prettier 迁移、排序、编辑器和 CI 格式化。 |
| `oxlint` | 使用 Oxlint 1.86，覆盖配置、规则、插件、类型感知检查、Vite+ 和 ESLint 迁移。 |
| `paper` | 使用 Paper MCP 设计界面，同步组件和令牌，编辑图像和着色器，并导出资源或代码。 |
| `permix` | 使用 Permix 4.3 构建类型安全的权限系统，覆盖设置、检查、SSR、React、Next 和 Nest。 |
| `phaser` | 使用 Phaser 4.2 构建 HTML5 游戏，覆盖场景、物理、地图、滤镜、框架集成、性能和 v3 到 v4 迁移。 |
| `plain-language` | 持续执行 ASD-STE100 简明技术英语和清晰命名。 |
| `playwright` | 使用 Playwright 1.63 构建、评审、调试、配置或规划浏览器自动化和 E2E 测试。 |
| `polar` | 使用 Polar.sh 和 SDK 1.0 处理商户代收、结账、客户、订阅、权益、用量计费、Webhook 和 Better Auth 插件。 |
| `postgres` | 从 TypeScript 设计 PostgreSQL 18 Schema，覆盖索引、EXPLAIN、锁、零停机迁移、连接池、RLS 和运维。 |
| `prove-it` | 在声称完成或修复前提供真实证据，包括输出、失败后通过的测试、截图或其他验证结果。 |
| `react` | 开发、调试、迁移或评审 React 19.3 应用，检查组件边界和状态归属。 |
| `react-aria` | 使用 React Aria Components 1.22、React Aria hooks、React Stately 和国际化包。 |
| `react-email` | 使用 React Email 6.11 构建邮件模板，覆盖组件、Tailwind、CLI、渲染、发送和编辑器。 |
| `react-scan` | 使用 React Scan 0.5.7 调试渲染性能，覆盖开发配置、检查器、Playwright 探针、重新挂载、布局跳动和长帧。 |
| `redis` | 从 TypeScript 使用 Redis 8 和 Valkey 9，覆盖客户端、缓存、限流、锁、Streams、Lua、内存、高可用和安全。 |
| `remotion` | 使用 Remotion 4.0.532 构建程序化 React 视频，覆盖合成、动画、媒体、字幕、特效、Studio、Player、SSR、Lambda 和 Web 渲染。 |
| `research` | 快速查证、深度研究、追踪代码与 Git 历史，或更新已有报告。 |
| `schema-dts` | 使用 Google schema-dts v2 构建类型安全的 Schema.org JSON-LD。 |
| `self-improve` | 一次性设置 AGENTS.md 规则、永久 Bun 脚本、运行手册和有限范围的质量改进。 |
| `sentry` | 使用 Sentry JS SDK 11 处理错误、Span、Replay、日志、指标、Source Map 和框架包，并覆盖 v10 到 v11 迁移。 |
| `seo` | 执行完整 SEO 工作流，覆盖抓取、索引、页面、文案、链接、研究、Schema、GEO、国际化、本地和电商。 |
| `setup-codebase-docs` | 一次性设置私有 Blume 人类文档和代理文档应用，并迁移文档、运行手册和 AGENTS.md 规则。 |
| `setup-product-docs` | 按需创建项目概览、客户画像、竞品分析或文案规范。 |
| `storybook` | 使用 Storybook 10.6 构建、评审、调试、配置、迁移或规划 UI 工作台。 |
| `stripe` | 使用 stripe-node 23 处理 Stripe 支付和计费，覆盖 Checkout、Webhook、订阅、用量、权益、Connect 和 API 版本迁移。 |
| `stylex` | 配置 StyleX，构建类型化组件和主题，迁移样式，并诊断生产环境 CSS 缺失。 |
| `subagents` | 将复杂工作拆分为安全且互不重叠的任务，并协调子代理结果。 |
| `t3-env` | 使用 T3 Env 构建类型安全的环境变量，覆盖 `createEnv`、服务端与客户端分离、Standard Schema 和预设。 |
| `tailwind` | 构建、评审、调试、配置或迁移 Tailwind CSS v4.3 项目。 |
| `tailwind-variants` | 使用 Tailwind Variants 构建、评审、调试或迁移 Tailwind class 配方。 |
| `takumi` | 使用 takumi-js 2.14 将 JSX 或 HTML 渲染为 OG 图像和动画，不依赖无头浏览器。 |
| `tanstack-charts` | 构建、评审、调试、迁移或规划 TanStack Charts Alpha 可视化。 |
| `tanstack-db` | 使用 TanStack DB 0.12 beta 构建集合、实时查询、乐观更新和 Query 到 DB 迁移。 |
| `tanstack-form` | 构建、评审、调试、迁移或规划 TanStack Form React 表单。 |
| `tanstack-hotkeys` | 构建、评审、调试、迁移或规划 TanStack Hotkeys 快捷键系统。 |
| `tanstack-query` | 构建、评审、调试、迁移或规划 TanStack Query 服务端状态代码。 |
| `tanstack-router` | 构建、评审、调试、配置、迁移或规划 TanStack Router 应用。 |
| `tanstack-start` | 开发、评审、调试或迁移 TanStack Start 应用，按需评审路由和模块架构。 |
| `tanstack-store` | 构建、评审、调试、迁移或规划 TanStack Store 状态管理。 |
| `tanstack-table` | 构建、评审、调试、迁移或规划 TanStack Table React 表格。 |
| `tanstack-virtual` | 使用 TanStack Virtual 3 构建 React 列表、网格、表格和聊天流，覆盖动态高度、滚动、粘性项目、无限加载和测试。 |
| `technical-design` | 设计或评审技术方案，在实施前复核接口、数据模型、迁移和验证方法。 |
| `testcontainers` | 使用 Testcontainers 构建、评审、调试、配置或规划依赖真实 Docker 的集成测试。 |
| `threejs` | 使用 Three.js r186 构建 3D 图形，覆盖场景、渲染循环、PBR、glTF、WebGPU、TSL、后处理、性能、R3F、drei 和版本迁移。 |
| `tldts` | 使用 tldts v7 解析主机名、可注册域名、子域名和公共后缀。 |
| `tsdown` | 使用 tsdown 0.23 和 Rolldown 打包库，覆盖配置、dts、导出、依赖、监听、解包、升级和 tsup 迁移。 |
| `turborepo` | 配置 Turborepo 2.11 任务、缓存、过滤器、Docker 和 CI，按需评审工作区架构。 |
| `ua-parser` | 使用 UAParser.js v2 检测 User-Agent，覆盖 OSS、PRO、Client Hints、机器人和扩展。 |
| `ultraplan` | 在对话中规划、编码前起草 PR 说明，或按需保存分阶段计划。 |
| `unsmell` | 清理代码、合并重复规则、梳理依赖，或提出文件拆分和路径简化方案。 |
| `upgrade-deps` | 在验证过的依赖组中安全升级 JavaScript 或 TypeScript 依赖，覆盖基线、安全、发布年龄和回滚。 |
| `visx` | 使用 Airbnb visx React 与 D3 可视化原语和 XYChart，并覆盖 v3 到 v4 迁移。 |
| `vite` | 使用 Vite 8.3，覆盖配置、Rolldown、Oxc 构建、插件、SSR 和 v7 到 v8 迁移。 |
| `vitest` | 使用 Vitest 5，处理 Mock、覆盖率、浏览器测试和迁移，按需规划测试架构。 |
| `wxt` | 使用 WXT 0.21 构建、测试、迁移和发布浏览器扩展，覆盖入口、内容脚本 UI、存储、SPA 抓取、MV3、Playwright 和提交。 |
| `xstate` | 使用 XState 5.33 状态图和 Actor，覆盖建模、类型、动作、调用、生成、持久化、检查、React 适配器和迁移。 |
| `zod` | 使用 Zod 4.6 构建、评审、调试、迁移或规划验证和 Schema 代码。 |

## 旧技能迁移

请在提示词和 `--skill` 参数中使用新名称。旧名称不再作为别名提供。
如已安装旧技能，请安装对应的新技能，并更新保存的提示词。
评审默认只读。如需同时修复，请明确说明。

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

只需消息草稿时用 `$git-ship 只拟消息`。本地提交后默认停止，不会自动推送。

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
- 使用 `--all` 为所有支持的代理安装全部技能。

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
