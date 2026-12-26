# research 使用说明

按问题选择研究深度。默认在对话中给出结论、来源、推断和待核实项，不修改项目。

## 常用请求

- `$research 查一下这个项目在哪里校验输入，列出文件和行号。`
- `$research 深入比较两个消息队列，核对项目约束和官方资料。`
- `$research codebase 追踪权限校验从哪次提交开始生效。`
- `$research draft 只写一份竞品研究提示词。`
- `$research process 整理我提供的报告，指出相互冲突的证据。`
- `$research refresh 更新已有报告中可能过时的结论。`

## 深度研究

可以指定市场、行业、技术、竞品、用户反馈或学术文献。深度外部研究先对齐范围。只要简短查证时直接说明问题即可。

需要留档时，明确要求保存 HTML 简报。每个主题使用一个 `docs/research/research-<topic-slug>/research-briefing.html`。续研可提供旧简报。脚本命令见[工具说明](references/tooling.md)。
