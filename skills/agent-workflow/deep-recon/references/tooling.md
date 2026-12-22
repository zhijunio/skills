# 脚本命令指南

以下命令使用技能目录中的 `scripts/recon_kit.py`。将 `{skill-root}` 替换为 `deep-recon` 技能目录的实际路径。脚本向标准输出返回 JSON，退出码 `0` 表示通过，`1` 表示有待处理项，`2` 表示参数或输入错误。

研究中间文件放在系统临时工作区，不放入项目目录。以下示例中的 `{work-dir}` 代表该临时目录；完成后只将 `research-briefing.html` 留在项目中。

## 建立研究目录

主题 slug 保持中文和其他 Unicode 字母数字：

```sh
python3 "{skill-root}/scripts/recon_kit.py" slug "物联网平台" --type market
```

默认目录名为 `research-<topic-slug>`。确认计划后创建台账：

```sh
python3 "{skill-root}/scripts/recon_kit.py" ledger "{work-dir}/research-物联网平台" \
  --field topic="物联网平台" \
  --field type=market \
  --field decision="是否进入该市场"
```

`ledger` 只在台账不存在时创建 `claims.md`；再次调用不会覆盖已有台账。

## 追加研究记录

使用 `log` 追加决定、来源批次、主张、假设、问题或事件。多项同类记录可重复传入 `--text`：

```sh
python3 "{skill-root}/scripts/recon_kit.py" log "{work-dir}/research-物联网平台" \
  --type claim \
  --text "ref=[1] status=verified class=market-size pub=2026-11 — 可服务市场规模约为 X"
```

主张记录必须包含 `status=<状态>`；有引用时使用 `ref=[编号]`。状态变化追加一条相同 `ref` 的新记录，不改写旧记录。统计时同一引用采用最后一次记录的状态：

```sh
python3 "{skill-root}/scripts/recon_kit.py" tally "{work-dir}/research-物联网平台/claims.md"
```

代码库研究的主张记录另加 `kind=code` 或 `kind=history`，例如 `ref=[2] status=unverified kind=code — path/to/file:12 (symbol) @ abc123 证明了什么`。

## 复核时效

从台账提取需跟踪主张的类别和发布日期，整理为 JSON 数组；再从相关类型包整理类别对应的有效月数，作为 JSON 对象传给 `staleness`。例如 `claims.json` 可写为：

```json
[{"claim":"可服务市场规模约为 X","class":"market-size","pub_date":"2026-11-01"}]
```

运行计算，到期项会返回退出码 `1`：

```sh
python3 "{skill-root}/scripts/recon_kit.py" staleness claims.json \
  --windows '{"market-size":18,"pricing":3}'
```

可用 `--today YYYY-MM-DD` 固定计算日期，便于复核历史报告。日期可用 `YYYY`、`YYYY-MM` 或 `YYYY-MM-DD`。

## 核对报告与代码引用

```sh
python3 "{skill-root}/scripts/recon_kit.py" citations report.md
python3 "{skill-root}/scripts/recon_kit.py" escape-sources report.md
python3 "{skill-root}/scripts/recon_kit.py" anchors report.md --repo "/path/to/repository" --at HEAD
python3 "{skill-root}/scripts/recon_kit.py" state "docs/research/research-物联网平台/research-briefing.html" --output "{work-dir}/state.json"
```

- `citations` 核对正文 `[n]` 与来源附录是否一一对应。
- `escape-sources` 输出转义后的来源表 HTML；只有有效的 HTTP(S) 链接会生成链接。
- `anchors` 核对 `path:line (symbol) @ sha` 和 `sha "subject" #pr`。可将 `--at` 设为报告所依据的提交；省略时使用 `HEAD`。
- `state` 提取并校验 HTML 中的 `deep-recon/v1` 状态块；`--output` 指向临时 JSON 文件，供续研恢复报告和主张台账。
