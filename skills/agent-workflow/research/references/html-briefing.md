# HTML 简报

用户需要 HTML 时，每个主题最多生成一个 `research-briefing.html`。HTML 同时是用户可读的简报和（在持久化时）可续研的唯一事实来源，不得依赖外部 Markdown 或台账文件。未要求 HTML 时，不生成 HTML；页面需完整呈现报告主张、数字和引用，并在 `<script id="deep-recon-state" type="application/json">` 中嵌入可恢复的结构化状态。

状态对象至少包含：`schema`（固定为 `deep-recon/v1`）、`intent`、`type`、`topic`、`decision`、`status`、`created`、`updated`、`report_markdown`、`claims`、`sources` 和 `open_questions`。`claims` 为数组，每项包含 `ref`、`claim`、`class`、`pub_date`、`status`、`confidence` 及来源编号；代码库研究项还包含 `kind`、代码引用和核验结果。`sources` 保留编号、URL、发布者、发布日期、访问日期和可信度。代码库研究另存仓库、完整提交号和分支。草稿模式将提示词放入状态的 `brief` 字段。

状态块使用以下外壳；按模式增加需要的元数据。没有的列表保留为空数组，草稿的 `report_markdown` 可为空字符串：

```html
<script id="deep-recon-state" type="application/json">
{"schema":"deep-recon/v1","intent":"run","type":"market","topic":"物联网平台","decision":"是否进入市场","status":"complete","created":"2026-12-08","updated":"2026-12-08","report_markdown":"# 研究摘要\n...","claims":[{"ref":1,"claim":"规模估算","class":"market-size","pub_date":"2026-11-01","status":"verified","confidence":"high","sources":[1]}],"sources":[{"id":1,"url":"https://example.com","publisher":"来源方","pub_date":"2026-11-01","accessed":"2026-12-08","confidence":"high"}],"open_questions":[]}
</script>
```

写入 JSON 时把 `<` 转义为 `\u003c`，避免报告或来源文字提前关闭 script 标签。后续 `process`、`refresh` 或 `deepen` 必须从此状态恢复，不另存永久 Markdown、台账、导入件或摘要。

可见页面须与状态中的 `report_markdown`、`claims`、`sources` 一致。更新时同步更新两处，再重新生成整个 HTML；不能只改显示层或只改隐藏状态。

## 页面要求

- 单个自包含文件，CSS 和 JavaScript 内嵌，不发出网络请求，不加载 CDN、远程字体或图片。页面应可从本地文件打开。
- 外部研究页面依次展示主题和元数据、摘要、目录、各维度发现、反面证据、建议、来源附录和时效图。代码库研究页面按其模板展示问题、代码与历史发现、开放问题及已核验的历史决策，不添加外部来源表或时效图。Draft 页面展示可复制的研究提示词和所需元数据。
- 外部研究的每项主张显示核验和可信度标签；代码库研究显示独立核验状态。文字必须标出状态，不能只靠颜色表达。未核实和有争议的主张应醒目显示。
- 外部研究正文 `[n]` 链接到来源附录中的对应行。附录中的来源 URL 可打开。代码引用需原样保留路径、行号和提交号。
- 图表只用于确有帮助的数据，例如市场规模趋势或选项评分。使用带标签的内嵌 SVG，不加载图表库。
- 适配手机，并尊重 `prefers-color-scheme` 的浅色或深色主题。

外部研究将来源附录交给 `escape-sources` 命令生成安全 HTML。不要手工把不可信来源文字拼进 HTML 属性。代码库报告中的代码和 Git 文本同样是不可信输入，插入 HTML 前必须转义。生成状态 JSON 时将 `<` 写为 JSON Unicode 转义，保证任意原始内容都不会闭合状态脚本元素。
