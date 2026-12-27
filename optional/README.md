# Optional skills · 可选技能

[Default catalog](../README.md) · [默认技能目录](../README.zh-CN.md)

## Categories 分类

| Category · 分类 | Count · 数量 | Folder · 目录 |
| --- | ---: | --- |
| [Media and graphics · 媒体与图形](#media) | 8 | [`media`](media/) |
| [Web data · 网页数据](#web-data) | 9 | [`web-data`](web-data/) |
| [Product design, docs, and billing · 产品设计、文档与支付](#product) | 5 | [`product`](product/) |
| [TypeScript backend · TypeScript 后端](#backend) | 16 | [`backend`](backend/) |
| [Frontend libraries · 前端组件与工具](#frontend) | 12 | [`frontend`](frontend/) |
| [TanStack](#tanstack) | 10 | [`tanstack`](tanstack/) |
| [Design and content · 设计与内容](#design-content) | 3 | [`design-content`](design-content/) |
| [Developer tools · 开发工具](#tooling) | 9 | [`tooling`](tooling/) |

## Install · 安装

This catalog contains 72 skills in eight categories. Run these commands from the repository root.
The first command lists the skills. The second installs only `remotion`. Use `bun run resolve skill:redis` to find a skill without installing it.

这里有 8 类共 72 个技能。在仓库根目录运行以下命令。第一条列出可选技能，第二条只安装 `remotion`。
把 `remotion` 换成表中的技能名即可。只查路径时可运行 `bun run resolve skill:redis`。点击名称查看中文使用说明。

```bash
bunx skills add ./optional --list
bunx skills add ./optional --skill remotion
```

Use `./optional` as the source for the skills below. Their names and prompts stay the same.

下列技能的安装来源已改为 `./optional`。技能名称和调用方式保持不变。

## media

| Skill · 技能 | Purpose | 用途 |
| --- | --- | --- |
| [`d3`](media/d3/README.md) | Build data visualizations with D3. | 用 D3 制作数据可视化。 |
| [`elevenlabs`](media/elevenlabs/README.md) | Integrate ElevenLabs voice and audio services. | 接入 ElevenLabs 语音和音频服务。 |
| [`mediabunny`](media/mediabunny/README.md) | Read, record, and convert media with TypeScript. | 使用 TypeScript 读取、录制和转换音视频。 |
| [`phaser`](media/phaser/README.md) | Build HTML5 games with Phaser. | 用 Phaser 开发 HTML5 游戏。 |
| [`remotion`](media/remotion/README.md) | Render videos with React and Remotion. | 用 React 和 Remotion 渲染视频。 |
| [`takumi`](media/takumi/README.md) | Render JSX or HTML as social images and animations. | 将 JSX 或 HTML 渲染成分享图和动画。 |
| [`threejs`](media/threejs/README.md) | Build interactive 3D scenes with Three.js. | 用 Three.js 构建交互式三维场景。 |
| [`visx`](media/visx/README.md) | Build React charts with visx and D3. | 用 visx 和 D3 制作 React 图表。 |

[Back to categories · 返回分类](#categories-分类)

## web-data

| Skill · 技能 | Purpose | 用途 |
| --- | --- | --- |
| [`crawlee`](web-data/crawlee/README.md) | Build and operate web crawlers with Crawlee. | 用 Crawlee 建立和运行爬虫。 |
| [`data-for-seo`](web-data/data-for-seo/README.md) | Query search data with DataForSEO MCP. | 用 DataForSEO MCP 查询搜索数据。 |
| [`feedsmith`](web-data/feedsmith/README.md) | Read and generate RSS, Atom, and JSON feeds. | 读取和生成 RSS、Atom 和 JSON 订阅源。 |
| [`fxembed`](web-data/fxembed/README.md) | Read public X and Bluesky posts through FxEmbed. | 通过 FxEmbed 读取公开的 X 和 Bluesky 帖子。 |
| [`impit`](web-data/impit/README.md) | Use the Impit HTTP client. | 使用 Impit HTTP 客户端。 |
| [`ipaddr-js`](web-data/ipaddr-js/README.md) | Parse and validate IPv4 and IPv6 addresses. | 解析和验证 IPv4 与 IPv6 地址。 |
| [`is-bot`](web-data/is-bot/README.md) | Detect crawlers from User-Agent strings. | 根据 User-Agent 识别爬虫。 |
| [`tldts`](web-data/tldts/README.md) | Find registrable domains, subdomains, and public suffixes. | 识别可注册域名、子域名和公共后缀。 |
| [`ua-parser`](web-data/ua-parser/README.md) | Identify browsers, operating systems, and devices. | 识别浏览器、操作系统和设备。 |

[Back to categories · 返回分类](#categories-分类)

## product

| Skill · 技能 | Purpose | 用途 |
| --- | --- | --- |
| [`blume`](product/blume/README.md) | Build and maintain Blume documentation sites. | 搭建和维护 Blume 文档站点。 |
| [`mobbin`](product/mobbin/README.md) | Find examples of shipped interfaces with Mobbin MCP. | 用 Mobbin MCP 查找已上线产品的界面参考。 |
| [`paper`](product/paper/README.md) | Edit artboards and export assets with Paper MCP. | 用 Paper MCP 编辑画板并导出资源。 |
| [`polar`](product/polar/README.md) | Integrate Polar payments and subscriptions. | 接入 Polar 支付和订阅。 |
| [`setup-codebase-docs`](product/setup-codebase-docs/README.md) | Set up private Blume documentation for people and agents. | 为团队和 Agent 建立私有 Blume 文档站点。 |

[Back to categories · 返回分类](#categories-分类)

## backend

| Skill · 技能 | Purpose | 用途 |
| --- | --- | --- |
| [`better-auth`](backend/better-auth/README.md) | TypeScript auth with better-auth 1.7 (≥1.7.7 security baseline), official plugins, adapters, and security. | 使用 better-auth 1.7 构建 TypeScript 认证，覆盖官方插件、适配器和安全问题。 |
| [`bullmq`](backend/bullmq/README.md) | Build, review, debug, operate, or migrate BullMQ 6 Redis/Postgres job queues. | 构建、评审、调试、运行或迁移 BullMQ 6 Redis 与 PostgreSQL 任务队列。 |
| [`clickhouse`](backend/clickhouse/README.md) | ClickHouse OLAP from TypeScript: @clickhouse/client, MergeTree, ingest, and Cloud. | 使用 TypeScript 和 `@clickhouse/client` 构建 ClickHouse OLAP 数据系统，覆盖 MergeTree 和 Cloud。 |
| [`drizzle-orm`](backend/drizzle-orm/README.md) | Drizzle ORM 1.0 RC (not 0.x): schema, RQBv2, kit, seed, validators, and Effect drivers. | 使用 Drizzle ORM 1.0 RC，覆盖 Schema、RQBv2、Kit、Seed、验证器和 Effect 驱动。 |
| [`effect`](backend/effect/README.md) | Enforce consistent Effect 4.x (stable LTS) application code, thin framework adapters, RC→4.0 migration, and a complete module and package index. | 在应用中统一使用 Effect 4.x，保持框架适配层精简，并覆盖 RC 到 4.0 迁移。 |
| [`elysia`](backend/elysia/README.md) | Build, test, and deploy Elysia 1.4 apps, plan 2 beta migrations, or review module architecture. | 构建、测试和部署 Elysia 1.4 应用，规划 2 beta 迁移或评审模块架构。 |
| [`evlog`](backend/evlog/README.md) | Build, review, debug, configure, or migrate evlog 2.29 wide-event TypeScript logging (CLI map, drains, AI/eve, telemetry). | 构建、评审、调试、配置或迁移 evlog 2.29 宽事件 TypeScript 日志。 |
| [`heyapi`](backend/heyapi/README.md) | Hey API (`@hey-api/openapi-ts`): OpenAPI → TypeScript SDKs, validators, Query plugins. | 使用 Hey API 将 OpenAPI 转换为 TypeScript SDK、验证器和 Query 插件。 |
| [`kafka`](backend/kafka/README.md) | Apache Kafka from TypeScript: prefer @platformatic/kafka 2.13 (cooperative-sticky, KIP-848), topics, and delivery semantics. | 从 TypeScript 使用 Apache Kafka，覆盖 `@platformatic/kafka`、主题和消息交付语义。 |
| [`nitro`](backend/nitro/README.md) | Nitro v3 servers (3.0.260903-beta): file routes, route rules, Vite plugin, ocache/storage, and deploy-anywhere presets. | 使用 Nitro v3 构建服务器，覆盖文件路由、路由规则、Vite 插件、存储和部署预设。 |
| [`permix`](backend/permix/README.md) | Type-safe Permix 4.3 permissions: setup/check, SSR, React/Next/Nest, and server middleware. | 使用 Permix 4.3 构建类型安全的权限系统，覆盖设置、检查、SSR、React、Next 和 Nest。 |
| [`postgres`](backend/postgres/README.md) | PostgreSQL 18 schema design, indexing, EXPLAIN, locking, zero-downtime migrations, pooling, RLS, and ops from TypeScript (postgres.js, pg, Bun.SQL). | 从 TypeScript 设计 PostgreSQL 18 Schema，覆盖索引、EXPLAIN、锁、零停机迁移、连接池、RLS 和运维。 |
| [`redis`](backend/redis/README.md) | Redis 8 and Valkey 9 from TypeScript: client choice, caching, rate limits, locks, streams, Lua/Functions, memory, HA, and security. | 从 TypeScript 使用 Redis 8 和 Valkey 9，覆盖客户端、缓存、限流、锁、Streams、Lua、内存、高可用和安全。 |
| [`sentry`](backend/sentry/README.md) | Sentry JS SDK 11 for TS/JS: errors, span streaming, replay, logs, metrics, source maps, framework packages, and v10→v11 migration. | 使用 Sentry JS SDK 11 处理错误、Span、Replay、日志、指标、Source Map 和框架包，并覆盖 v10 到 v11 迁移。 |
| [`stripe`](backend/stripe/README.md) | Stripe payments and billing with stripe-node 23: Checkout, webhooks, subscriptions, usage, entitlements, Connect, API-version migration, and go-live. | 使用 stripe-node 23 处理 Stripe 支付和计费，覆盖 Checkout、Webhook、订阅、用量、权益、Connect 和 API 版本迁移。 |
| [`t3-env`](backend/t3-env/README.md) | Type-safe env vars with T3 Env: createEnv, server/client split, Standard Schema, presets. | 使用 T3 Env 构建类型安全的环境变量，覆盖 `createEnv`、服务端与客户端分离、Standard Schema 和预设。 |

[Back to categories · 返回分类](#categories-分类)

## frontend

| Skill · 技能 | Purpose | 用途 |
| --- | --- | --- |
| [`base-ui`](frontend/base-ui/README.md) | Build, review, migrate, or debug React UIs with Base UI 1.8 primitives. | 使用 Base UI 1.8 原语构建、评审、迁移或调试 React UI。 |
| [`compound-ui`](frontend/compound-ui/README.md) | Build or refactor React UI into shadcn-style compound components. | 将 React UI 构建或重构为 shadcn 风格的复合组件。 |
| [`hugeicons`](frontend/hugeicons/README.md) | Hugeicons with `@hugeicons/react` and the free and Pro icon packs: finding and checking names, rendering, a11y, Pro registry auth and install errors, all framework renderers, the hosted MCP server, and Lucide or old-package migration. | 使用 Hugeicons React 和图标包，覆盖查找、渲染、无障碍、Pro 注册表和旧包迁移。 |
| [`intlayer`](frontend/intlayer/README.md) | Build, review, configure, or debug Intlayer 9.6 i18n in TanStack Start React apps. | 在 TanStack Start React 应用中构建、评审、配置或调试 Intlayer 9.6 国际化。 |
| [`legend-state`](frontend/legend-state/README.md) | Build, review, migrate, and debug Legend-State v3 observable, React, persistence, and sync systems. | 构建、评审、迁移和调试 Legend-State v3 的可观察状态、React、持久化和同步系统。 |
| [`mantine-hooks`](frontend/mantine-hooks/README.md) | Use `@mantine/hooks` in React and audit or replace custom equivalents. | 使用 `@mantine/hooks`，检查或替换自定义 Hook。 |
| [`react-aria`](frontend/react-aria/README.md) | React Aria Components 1.22, `react-aria` hooks, `react-stately`, and `@internationalized/*`: all components, styling, forms, collections, drag and drop, i18n, SSR, and testing. | 使用 React Aria Components 1.22、React Aria hooks、React Stately 和国际化包。 |
| [`react-email`](frontend/react-email/README.md) | React Email 6.11 templates: components, Tailwind styling, CLI preview/export, render, sending, and the editor 1.7. | 使用 React Email 6.11 构建邮件模板，覆盖组件、Tailwind、CLI、渲染、发送和编辑器。 |
| [`react-scan`](frontend/react-scan/README.md) | React Scan 0.5.7 render debugging: dev-only setup per framework, reading outlines/inspector/slowdowns, a verified headless Playwright render probe, paste-in page probes for remounts, layout jumps, and long frames, cause-to-fix catalog, and before/after proof. | 使用 React Scan 0.5.7 调试渲染性能，覆盖开发配置、检查器、Playwright 探针、重新挂载、布局跳动和长帧。 |
| [`stylex`](frontend/stylex/README.md) | Configure StyleX, build typed components and themes, migrate styles, and diagnose missing production CSS. | 配置 StyleX，构建类型化组件和主题，迁移样式，并诊断生产环境 CSS 缺失。 |
| [`tailwind-variants`](frontend/tailwind-variants/README.md) | Build, review, debug, migrate, or plan Tailwind Variants class recipes. | 使用 Tailwind Variants 构建、评审、调试或迁移 Tailwind class 配方。 |
| [`xstate`](frontend/xstate/README.md) | XState 5.33 statecharts and actors: modeling method, setup/types, actions, invoke/spawn, persistence, inspection, React 6 and other adapters, @xstate/store 4, graph testing, Stately tooling, and v4→v5/v6-alpha migration. | 使用 XState 5.33 状态图和 Actor，覆盖建模、类型、动作、调用、生成、持久化、检查、React 适配器和迁移。 |

[Back to categories · 返回分类](#categories-分类)

## tanstack

| Skill · 技能 | Purpose | 用途 |
| --- | --- | --- |
| [`tanstack-charts`](tanstack/tanstack-charts/README.md) | Build, review, debug, migrate, or plan TanStack Charts Alpha visualizations. | 构建、评审、调试、迁移或规划 TanStack Charts Alpha 可视化。 |
| [`tanstack-db`](tanstack/tanstack-db/README.md) | Build, review, debug, migrate, or plan TanStack DB 0.12 beta collections, live queries, optimistic mutations, and Query-to-DB migration. | 使用 TanStack DB 0.12 beta 构建集合、实时查询、乐观更新和 Query 到 DB 迁移。 |
| [`tanstack-form`](tanstack/tanstack-form/README.md) | Build, review, debug, migrate, or plan TanStack Form React forms. | 构建、评审、调试、迁移或规划 TanStack Form React 表单。 |
| [`tanstack-hotkeys`](tanstack/tanstack-hotkeys/README.md) | Build, review, debug, migrate, or plan TanStack Hotkeys shortcut systems. | 构建、评审、调试、迁移或规划 TanStack Hotkeys 快捷键系统。 |
| [`tanstack-query`](tanstack/tanstack-query/README.md) | Build, review, debug, migrate, or plan TanStack Query server-state code. | 构建、评审、调试、迁移或规划 TanStack Query 服务端状态代码。 |
| [`tanstack-router`](tanstack/tanstack-router/README.md) | Build, review, debug, configure, migrate, or plan TanStack Router apps. | 构建、评审、调试、配置、迁移或规划 TanStack Router 应用。 |
| [`tanstack-start`](tanstack/tanstack-start/README.md) | Build, review, debug, or migrate TanStack Start apps. Review route and module architecture on request. | 开发、评审、调试或迁移 TanStack Start 应用，按需评审路由和模块架构。 |
| [`tanstack-store`](tanstack/tanstack-store/README.md) | Build, review, debug, migrate, or plan TanStack Store state management. | 构建、评审、调试、迁移或规划 TanStack Store 状态管理。 |
| [`tanstack-table`](tanstack/tanstack-table/README.md) | Build, review, debug, migrate, or plan TanStack Table React tables. | 构建、评审、调试、迁移或规划 TanStack Table React 表格。 |
| [`tanstack-virtual`](tanstack/tanstack-virtual/README.md) | TanStack Virtual 3 lists, grids, tables, and chat feeds in React: dynamic heights, window scroll, sticky items, infinite load, and testing. | 使用 TanStack Virtual 3 构建 React 列表、网格、表格和聊天流，覆盖动态高度、滚动、粘性项目、无限加载和测试。 |

[Back to categories · 返回分类](#categories-分类)

## design-content

| Skill · 技能 | Purpose | 用途 |
| --- | --- | --- |
| [`schema-dts`](design-content/schema-dts/README.md) | Type-safe Schema.org JSON-LD with Google schema-dts v2 (WithContext, Graph, Leaf types, gen 2.0.1). | 使用 Google schema-dts v2 构建类型安全的 Schema.org JSON-LD。 |
| [`seo`](design-content/seo/README.md) | Complete SEO playbook: crawl/index, on-page, copywriting, linking, research, schema, GEO, i18n, local, ecommerce, audits. | 执行完整 SEO 工作流，覆盖抓取、索引、页面、文案、链接、研究、Schema、GEO、国际化、本地和电商。 |
| [`setup-product-docs`](design-content/setup-product-docs/README.md) | Create selected root documents for project context, customer profiles, competitors, or writing rules. | 按需创建项目概览、客户画像、竞品分析或文案规范。 |

[Back to categories · 返回分类](#categories-分类)

## tooling

| Skill · 技能 | Purpose | 用途 |
| --- | --- | --- |
| [`clone-to-temp`](tooling/clone-to-temp/README.md) | Inspect repositories and datasets in an ignored temporary directory. | 在 Git 忽略的临时目录中只读查看仓库和数据集。 |
| [`decimal-js`](tooling/decimal-js/README.md) | decimal.js v10 arbitrary-precision math, money patterns, and rounding. | 使用 decimal.js v10 进行任意精度数学运算、金额计算和舍入。 |
| [`jsdoc`](tooling/jsdoc/README.md) | Purposeful JSDoc for complex or non-obvious TypeScript; no type-echo or narration. | 为复杂或非直观的 TypeScript 编写有目的的 JSDoc，不重复类型或叙述简单代码。 |
| [`knip`](tooling/knip/README.md) | Enforce a proper Knip 6.40 setup: minimal config, zero hints, production/strict runs, CI gate, triage, safe auto-fix, and v5 migration. | 配置和执行 Knip 6.40，查找未使用代码、依赖、文件和循环依赖，并设置 CI 门禁。 |
| [`oxfmt`](tooling/oxfmt/README.md) | Full Oxfmt 0.71 usage guide plus setup, Prettier migration, and CI formatting. | 使用 Oxfmt 0.71，覆盖配置、Prettier 迁移、排序、编辑器和 CI 格式化。 |
| [`oxlint`](tooling/oxlint/README.md) | Full Oxlint 1.86 usage guide plus setup, rules/plugins, type-aware lint, Vite+ lint, and ESLint migration. | 使用 Oxlint 1.86，覆盖配置、规则、插件、类型感知检查、Vite+ 和 ESLint 迁移。 |
| [`tsdown`](tooling/tsdown/README.md) | tsdown 0.23 Rolldown library bundler: config, dts generators, exports, deps, watch/unbundle, 0.22→0.23 upgrade, and tsup migration. | 使用 tsdown 0.23 和 Rolldown 打包库，覆盖配置、dts、导出、依赖、监听、解包、升级和 tsup 迁移。 |
| [`turborepo`](tooling/turborepo/README.md) | Configure Turborepo 2.11 tasks, caching, filters, Docker, and CI. Review workspace architecture on request. | 配置 Turborepo 2.11 任务、缓存、过滤器、Docker 和 CI，按需评审工作区架构。 |
| [`wxt`](tooling/wxt/README.md) | Build and publish browser extensions with WXT. | 用 WXT 开发和发布浏览器扩展。 |

[Back to categories · 返回分类](#categories-分类)
