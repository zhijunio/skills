# Agent Skills

[![Skills](https://img.shields.io/badge/skills-138-2563eb)](#技能)
[![Categories](https://img.shields.io/badge/categories-10-0891b2)](#分类)
[![README coverage](https://img.shields.io/badge/README%20coverage-138%2F138-16a34a)](#技能)
[![License](https://img.shields.io/github/license/zhijunio/skills)](LICENSE)

[English](README.md) | [简体中文](README.zh-CN.md)

这是一个按分类组织的 Agent 技能集合。默认文档语言为英文。每个技能都包含一个中文 README，用于说明技能作用、适用场景、使用方法和示例。

当前包含 138 个技能，分为 10 个分类。技能目录使用 `skills/<category>/<skill-name>/`，每个技能以 `SKILL.md` 作为入口。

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
| `are-you-sure` | 写代码前再次质疑计划中的 API 和实现方式，修订方案后再实现。 |
| `base-ui` | 使用 Base UI 1.8 原语构建、评审、迁移或调试 React UI。 |
| `better-auth` | 使用 better-auth 1.7 构建 TypeScript 认证，覆盖官方插件、适配器和安全问题。 |
| `blume` | 使用 Astro 构建 Blume 2.2 Markdown 文档站点，覆盖配置、MDX、导航、搜索、llms.txt、MCP、API 文档、国际化、CLI、部署和升级。 |
| `brainstorm` | 在只读探索中澄清需求、探索想法、比较技术方案、研究替代方案和了解代码库问题。 |
| `bullmq` | 构建、评审、调试、运行或迁移 BullMQ 6 Redis 与 PostgreSQL 任务队列。 |
| `bun` | 使用 Bun 1.4 运行时、包管理器、测试运行器、打包器、bunfig 和 Node 兼容功能。 |
| `clickhouse` | 使用 TypeScript 和 `@clickhouse/client` 构建 ClickHouse OLAP 数据系统，覆盖 MergeTree 和 Cloud。 |
| `clone-to-temp` | 将仓库和数据集只读拉取到被忽略的 `.temp/` 目录，不运行或安装其中内容。 |
| `code-review` | 基于证据评审代码变更、拉取请求、分支和仓库。 |
| `codex-image-gen` | 使用 Codex CLI 内置图像工具生成或编辑图像，包括透明背景 PNG 和背景移除。 |
| `compound-ui` | 将 React UI 构建或重构为 shadcn 风格的复合组件。 |
| `copywriting` | 为网站、应用和文档撰写简洁文案，并对技术文本使用 STE 规则。 |
| `crawlee` | 构建、扩展和部署 Crawlee 3.18 爬虫，覆盖爬虫选择、路由、存储、会话、代理、反拦截、Docker、Apify 和 v4 迁移。 |
| `create-durable-plan` | 在 `plans/<日期-slug>` 下创建包含图、契约、证据和文件配方的持久计划包。 |
| `d3` | 使用 D3.js 构建可视化，覆盖比例尺、图形、选择器、布局、地理数据和 React 集成。 |
| `data-for-seo` | 使用 DataForSEO MCP 获取排名、关键词、SERP、竞品、反向链接和 AI 搜索数据，并检查成本和大响应。 |
| `date-fns` | 使用 date-fns v4 处理日期时间，并覆盖 `@date-fns/tz` 和 `@date-fns/utc`。 |
| `debug` | 复现、缩小、排序假设、证明根因、修复根因、添加回归检查，并查找同类问题。 |
| `decimal-js` | 使用 decimal.js v10 进行任意精度数学运算、金额计算和舍入。 |
| `deduplicate` | 找出重复知识，建立唯一事实来源，并重新连接使用方。 |
| `deep-recon` | 为重要决策和代码库事实开展有证据的研究，覆盖 Git 历史和逐行核验。 |
| `design` | 执行 shadcn 网站视觉设计，覆盖令牌、字体、颜色、间距和表面样式。 |
| `design-engineer` | 诊断 UI 或 UX，提出多个方案，选择最佳方案并完成实现。 |
| `drizzle-orm` | 使用 Drizzle ORM 1.0 RC，覆盖 Schema、RQBv2、Kit、Seed、验证器和 Effect 驱动。 |
| `draft-critique` | 独立压力测试草稿、设计、计划和决策，并提出可执行的修订。 |
| `effect` | 在应用中统一使用 Effect 4.x，保持框架适配层精简，并覆盖 RC 到 4.0 迁移。 |
| `elevenlabs` | 使用 ElevenLabs 产品，覆盖 TTS、对话、Scribe STT、声音、音乐、音效、配音、Speech Engine、ElevenAgents、SDK、CLI 和 MCP。 |
| `elysia` | 构建、评审、调试、测试和部署 Elysia 1.4 应用，并规划 Elysia 2 beta 迁移。 |
| `elysia-architecture` | 执行可移植的 Elysia 项目结构，覆盖功能模块、路由、Schema 和所有权。 |
| `enforce-mantine-hooks` | 在行为保持不变或改善时，使用子代理将自定义代码替换为 `@mantine/hooks`。 |
| `evlog` | 构建、评审、调试、配置或迁移 evlog 2.29 宽事件 TypeScript 日志。 |
| `explain-like-pr` | 先撰写拉取请求说明，再按说明实现代码，覆盖内容、原因、方式、风险和测试。 |
| `feedsmith` | 使用 Feedsmith 3.0.x 解析和生成 TypeScript 的 RSS、Atom、RDF、JSON Feed 和 OPML。 |
| `fxembed` | 使用 FxEmbed API v2 读取公开的 X、Twitter 和 Bluesky 帖子、线程、媒体及用户资料。 |
| `fresh-eyes` | 像陌生评审者一样检查自己的 diff，处理遗留代码、命名、范围扩大和缺失状态。 |
| `forge-idea` | 通过聚焦问题和多视角压力测试打磨早期想法。 |
| `github-actions` | 为 Bun、TypeScript 和 Turborepo 配置 GitHub Actions CI/CD，覆盖缓存、质量门禁、OIDC、SHA 固定和发布。 |
| `git-commit` | 检查暂存变更，准备或确认 Conventional Commit 消息。 |
| `git-ship` | 完成已批准变更的分支创建、验证、PR 检查、压缩合并和同步。 |
| `grok` | 仅用于 Cursor IDE，将模型固定为 Grok 4.7。在 Codex 中跳过。 |
| `grilling` | 使用带有推荐答案的依赖感知决策访谈。 |
| `handoff` | 生成或接收代理间交接信息，让另一个会话可以继续工作。 |
| `heyapi` | 使用 Hey API 将 OpenAPI 转换为 TypeScript SDK、验证器和 Query 插件。 |
| `high-signal-tests` | 清理低价值单元测试，优先使用已有 E2E 和集成测试，并先记录失败模式。 |
| `hugeicons` | 使用 Hugeicons React 和图标包，覆盖查找、渲染、无障碍、Pro 注册表和旧包迁移。 |
| `impit` | 使用 Apify Impit 处理带浏览器仿真的 HTTP，覆盖 Node、Python 和 Rust。 |
| `improve-prompt` | 将粗略请求改写为清晰、适度和可执行的提示词，但不执行请求内容。 |
| `intlayer` | 在 TanStack Start React 应用中构建、评审、配置或调试 Intlayer 9.6 国际化。 |
| `ipaddr-js` | 使用 ipaddr.js v2 解析 IPv4 与 IPv6，覆盖 CIDR、范围分类、SSRF 防护和代理白名单。 |
| `is-bot` | 使用 isbot v5 根据 User-Agent 检测自我标识的机器人、爬虫和蜘蛛。 |
| `iterate` | 围绕明确质量标准多轮重做目标，每轮提供证据并设置停止条件。 |
| `jsdoc` | 为复杂或非直观的 TypeScript 编写有目的的 JSDoc，不重复类型或叙述简单代码。 |
| `kafka` | 从 TypeScript 使用 Apache Kafka，覆盖 `@platformatic/kafka`、主题和消息交付语义。 |
| `kill-legacy` | 移除遗留、弃用、兼容垫片和回退代码路径。 |
| `knip` | 配置和执行 Knip 6.40，查找未使用代码、依赖、文件和循环依赖，并设置 CI 门禁。 |
| `learn-motion` | 逐帧测量动画，并为 CSS、WAAPI、Motion、GSAP 或原生实现生成重建方案。 |
| `learn-ui` | 分析 UI、应用、视频或截图，输出结构、视觉、状态、行为、动效、技术栈和复现方案。 |
| `legend-state` | 构建、评审、迁移和调试 Legend-State v3 的可观察状态、React、持久化和同步系统。 |
| `loop` | 实现、评审、修复并重复执行，直到没有可执行的评审问题。 |
| `mantine-hooks` | 只使用 `@mantine/hooks` 构建、评审、调试、迁移或规划 React 代码。 |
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
| `party-mode` | 主持多角色圆桌讨论，并配置可复用的角色组。 |
| `plain-language` | 持续执行 ASD-STE100 简明技术英语和清晰命名。 |
| `playwright` | 使用 Playwright 1.63 构建、评审、调试、配置或规划浏览器自动化和 E2E 测试。 |
| `polar` | 使用 Polar.sh 和 SDK 1.0 处理商户代收、结账、客户、订阅、权益、用量计费、Webhook 和 Better Auth 插件。 |
| `postgres` | 从 TypeScript 设计 PostgreSQL 18 Schema，覆盖索引、EXPLAIN、锁、零停机迁移、连接池、RLS 和运维。 |
| `prove-it` | 在声称完成或修复前提供真实证据，包括输出、失败后通过的测试、截图或其他验证结果。 |
| `react` | 使用 React 19.3 构建、评审、调试、迁移或规划应用。 |
| `react-aria` | 使用 React Aria Components 1.22、React Aria hooks、React Stately 和国际化包。 |
| `react-boundaries` | 执行叶子模块拥有状态和查询的边界规则，避免属性传递中心，并兼容 TanStack。 |
| `react-email` | 使用 React Email 6.11 构建邮件模板，覆盖组件、Tailwind、CLI、渲染、发送和编辑器。 |
| `react-scan` | 使用 React Scan 0.5.7 调试渲染性能，覆盖开发配置、检查器、Playwright 探针、重新挂载、布局跳动和长帧。 |
| `redis` | 从 TypeScript 使用 Redis 8 和 Valkey 9，覆盖客户端、缓存、限流、锁、Streams、Lua、内存、高可用和安全。 |
| `remotion` | 使用 Remotion 4.0.532 构建程序化 React 视频，覆盖合成、动画、媒体、字幕、特效、Studio、Player、SSR、Lambda 和 Web 渲染。 |
| `reorganize` | 拆分过大的文件，并将相关代码组织到清晰的目录树中。 |
| `research` | 在提出下一步建议前研究外部来源和代码库证据。 |
| `schema-dts` | 使用 Google schema-dts v2 构建类型安全的 Schema.org JSON-LD。 |
| `self-improve` | 一次性设置 AGENTS.md 规则、永久 Bun 脚本、运行手册和有限范围的质量改进。 |
| `sentry` | 使用 Sentry JS SDK 11 处理错误、Span、Replay、日志、指标、Source Map 和框架包，并覆盖 v10 到 v11 迁移。 |
| `seo` | 执行完整 SEO 工作流，覆盖抓取、索引、页面、文案、链接、研究、Schema、GEO、国际化、本地和电商。 |
| `setup-codebase-docs` | 一次性设置私有 Blume 人类文档和代理文档应用，并迁移文档、运行手册和 AGENTS.md 规则。 |
| `setup-competitors-md` | 一次性创建 `COMPETITORS.md`，记录竞品、替代方案和差异化。 |
| `setup-copywriting-md` | 一次性根据项目文案和竞品信息创建 `COPYWRITING.md`。 |
| `setup-icp-md` | 一次性创建当前项目的 `ICP.md` 理想客户画像。 |
| `setup-project-md` | 一次性根据代码和用户上下文创建 `PROJECT.md` 产品与代码库概览。 |
| `simplify-layout` | 缩短文件和目录名称，并分组相关模块，让路径易于阅读。 |
| `storybook` | 使用 Storybook 10.6 构建、评审、调试、配置、迁移或规划 UI 工作台。 |
| `stripe` | 使用 stripe-node 23 处理 Stripe 支付和计费，覆盖 Checkout、Webhook、订阅、用量、权益、Connect 和 API 版本迁移。 |
| `stylex` | 配置 StyleX，构建类型化组件和主题，迁移样式，并诊断生产环境 CSS 缺失。 |
| `subagents` | 将复杂工作拆分为安全且互不重叠的任务，并协调子代理结果。 |
| `supa-review` | 全面评审 Git 变更或指定目标，并加载相关技能和研究。 |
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
| `tanstack-start` | 构建、评审、调试、配置、迁移或规划 TanStack Start 应用。 |
| `tanstack-start-architecture` | 执行可移植的 TanStack Start 项目结构，覆盖文件路由、页面目录、模块和边界。 |
| `tanstack-store` | 构建、评审、调试、迁移或规划 TanStack Store 状态管理。 |
| `tanstack-table` | 构建、评审、调试、迁移或规划 TanStack Table React 表格。 |
| `tanstack-virtual` | 使用 TanStack Virtual 3 构建 React 列表、网格、表格和聊天流，覆盖动态高度、滚动、粘性项目、无限加载和测试。 |
| `technical-design` | 根据已确认需求提出或评审架构、API、数据模型、权限、迁移和可测试性方案。 |
| `testcontainers` | 使用 Testcontainers 构建、评审、调试、配置或规划依赖真实 Docker 的集成测试。 |
| `threejs` | 使用 Three.js r186 构建 3D 图形，覆盖场景、渲染循环、PBR、glTF、WebGPU、TSL、后处理、性能、R3F、drei 和版本迁移。 |
| `tldts` | 使用 tldts v7 解析主机名、可注册域名、子域名和公共后缀。 |
| `tsdown` | 使用 tsdown 0.23 和 Rolldown 打包库，覆盖配置、dts、导出、依赖、监听、解包、升级和 tsup 迁移。 |
| `turborepo` | 使用 Turborepo 2.11，覆盖任务、延迟哈希、缓存、过滤器、标签、Prune、Docker、CI 和实验性语言工具链。 |
| `turborepo-architecture` | 执行可移植的 Turborepo monorepo 结构、Turbo 规则和边界。 |
| `ua-parser` | 使用 UAParser.js v2 检测 User-Agent，覆盖 OSS、PRO、Client Hints、机器人和扩展。 |
| `ultraplan` | 通过详细规划问题和推荐答案，在工作开始前生成精确的实现计划。 |
| `unsmell` | 在代码库或指定范围内查找并修复可维护性问题。 |
| `untangle` | 减少不必要的导入，处理 barrel、side-effect import、中心模块、循环和边界泄漏。 |
| `upgrade-deps` | 在验证过的依赖组中安全升级 JavaScript 或 TypeScript 依赖，覆盖基线、安全、发布年龄和回滚。 |
| `visx` | 使用 Airbnb visx React 与 D3 可视化原语和 XYChart，并覆盖 v3 到 v4 迁移。 |
| `vite` | 使用 Vite 8.3，覆盖配置、Rolldown、Oxc 构建、插件、SSR 和 v7 到 v8 迁移。 |
| `vitest` | 使用 Vitest 5，覆盖配置、Mock、覆盖率、浏览器模式、项目和 Jest 到 Vitest 迁移。 |
| `vitest-architecture` | 执行可移植的 Vitest 5 结构，覆盖单元与集成项目、测试目录、脚本和高价值测试规则。 |
| `what-would-break` | 在完成变更后列出可能的破坏方式，并逐项检查。 |
| `wxt` | 使用 WXT 0.21 构建、测试、迁移和发布浏览器扩展，覆盖入口、内容脚本 UI、存储、SPA 抓取、MV3、Playwright 和提交。 |
| `xstate` | 使用 XState 5.33 状态图和 Actor，覆盖建模、类型、动作、调用、生成、持久化、检查、React 适配器和迁移。 |
| `zod` | 使用 Zod 4.6 构建、评审、调试、迁移或规划验证和 Schema 代码。 |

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
- `SKILL.md` 的 frontmatter 包含 `name` 和 `description`。
- `description` 说明技能作用和触发场景。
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
| [mattpocock/skills](https://github.com/mattpocock/skills) | `grilling` 使用的决策访谈方法。 |
