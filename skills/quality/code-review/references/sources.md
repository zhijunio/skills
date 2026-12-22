# 审核依据与参考来源

本文件集中维护审核原则和研究资料的出处。审核指南保持自包含；需要解释原则来源或核实研究背景时，再查阅相关来源。来源提供背景，不代替项目契约、代码路径和问题证据。

## 设计与架构原则

| 来源 | 类型与用途 |
| --- | --- |
| [Clean Code: A Handbook of Agile Software Craftsmanship — Robert C. Martin](https://www.pearson.com/en-us/subject-catalog/p/clean-code-a-handbook-of-agile-software-craftsmanship-2nd-edition/P200000013239/9780135398579) | 专著；命名、函数表达和设计启发。具体阈值不作为跨项目的判错规则。 |
| [The Boy Scout Rule — Clean Code sample](https://ptgmedia.pearsoncmg.com/images/9780132350884/samplepages/0132350882_Sample.pdf#page=24) | 出版社提供的专著节选；支持渐进改善代码的原则。用于本次直接触及的范围，不授权无关重构或扩大审查归因。 |
| [Command Query Separation — Martin Fowler](https://martinfowler.com/bliki/CommandQuerySeparation.html) | 设计原则文章；查询与命令的职责边界。 |
| [Refactoring — Martin Fowler](https://martinfowler.com/books/refactoring.html) | 专著；行为保持不变的重构概念与方法。 |
| [YAGNI — Martin Fowler](https://martinfowler.com/bliki/Yagni.html) | 设计原则文章；评估尚无需求支撑的实现。 |
| [DRY — The Pragmatic Programmer](https://media.pragprog.com/titles/tpp20/dry.pdf) | 专著节选；区分知识重复与表面代码相似。 |
| [The Wrong Abstraction — Sandi Metz](https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction) | 实践文章；评估抽象带来的维护成本及特殊分支。 |
| [SOLID Principles — Uncle Bob archive](http://butunclebob.com/ArticleS.UncleBob.PrinciplesOfOod) | 原则汇总；作为架构调查角度，不作为机械判错清单。 |
| [SRP — Uncle Bob](https://blog.cleancoder.com/uncle-bob/2014/05/08/SingleReponsibilityPrinciple.html) | 设计原则文章；分析职责变化的原因。 |
| [OCP — Uncle Bob](https://blog.cleancoder.com/uncle-bob/2014/05/12/TheOpenClosedPrinciple.html) | 设计原则文章；分析变化点与扩展机制。 |
| [Liskov and Wing: A Behavioral Notion of Subtyping](https://www.labri.fr/perso/clement/enseignements/ao/LSP.pdf) | 研究论文；替代类型的行为契约。 |
| [Dependency Inversion Principle — Object Mentor archive](https://web.archive.org/web/20150924054349/http://www.objectmentor.com/resources/articles/Principles_and_Patterns.pdf) | 设计材料存档；依赖边界与抽象方向。 |

## 注释与 AI 辅助开发

| 来源 | 类型与用途 |
| --- | --- |
| [Code Needs Comments](https://arxiv.org/html/2402.13013v1) | 研究文章；作为注释价值与代码理解的研究背景，不推导出注释越多越好或越少越好。 |
| [No Comments — Cursor plugin](https://github.com/cursor/plugins/blob/main/pstack/skills/no-comments/SKILL.md) | 特定的注释清理工作流；用于启发核实约束性注释及将约束编码到类型、测试或 CI 的做法，不作为普遍禁用注释的规则。 |
| [Package Hallucinations — USENIX Security 2025](https://www.usenix.org/system/files/conference/usenixsecurity25/sec25cycle1-prepub-742-spracklen.pdf) | 安全研究论文；AI 生成代码中的虚构软件包风险。 |
| [AI-Generated Code Considered Harmful](https://arxiv.org/abs/2409.19182) | arXiv 研究预印本；AI 生成代码风险的讨论材料，结论需结合论文方法和适用范围。 |
| [A Deep Dive Into LLM Code Generation Mistakes](https://arxiv.org/abs/2411.01414) | arXiv 研究预印本；代码生成失误类型的研究背景。 |
| [Patterns for Reducing Friction in AI-Assisted Development — Martin Fowler](https://martinfowler.com/articles/reduce-friction-ai/) | 实践文章；AI 辅助开发中的工程流程经验。 |
| [GitClear AI Code Quality 2025](https://www.gitclear.com/ai_assistant_code_quality_2025_research) | 行业报告；方法和样本范围相关的趋势材料，不单独证明某段代码有缺陷。 |
| [Claude Code issue 6984](https://github.com/anthropics/claude-code/issues/6984)；[Karpathy on exception suppression](https://x.com/karpathy/status/1976077806443569355) | 个案和个人观察；仅作失误示例，不作为普遍发生率或规范依据。 |

## 技能设计参考

| 来源 | 借鉴内容与适用边界 |
| --- | --- |
| [Clean Code Guard](https://github.com/amElnagdy/guard-skills/tree/master/skills/clean-code-guard)、[Review Checklist](https://github.com/amElnagdy/guard-skills/blob/master/skills/clean-code-guard/references/review-checklist.md)、[AI Failure Modes](https://github.com/amElnagdy/guard-skills/blob/master/skills/clean-code-guard/references/ai-failure-modes.md)、[DRY/KISS/YAGNI](https://github.com/amElnagdy/guard-skills/blob/master/skills/clean-code-guard/references/dry-kiss-yagni.md) | 借鉴清单组织、示例对照和候选失误信号，并适配为按风险加载的参考文件。外部规则只提供检查思路；本技能不照搬固定复杂度阈值、名称禁用表或机械抽象规则，正式发现仍须依据项目契约、可达路径和具体影响核实。 |

## 复杂度与度量

| 来源 | 类型与用途 |
| --- | --- |
| [McCabe NIST 235r](https://www.mccabe.com/pdf/mccabe-nist235r.pdf) | 技术报告；圈复杂度的定义和度量背景。 |
| [Cognitive Complexity — SonarSource](https://www.sonarsource.com/docs/CognitiveComplexity.pdf) | 工具厂商方法说明；认知复杂度的度量背景。 |
| [Cyclomatic Complexity Threshold Guidance — ReSharper](https://github.com/JetBrains/resharper-cyclomatic-complexity/blob/master/docs/ThresholdGuidance.md) | 工具指导；阈值应结合语言、项目和工具配置理解。 |

## 使用边界

- 优先使用原始论文、作者文章、官方文档或项目实际契约。研究预印本、行业报告和个案观察应按其证据类型解释，不混为同一强度的结论。
- 指标阈值、设计原则和研究趋势只能帮助提出检查问题；不能单独证明缺陷、影响范围或修复优先级。
- 报告具体发现仍需验证触发路径、项目预期、实际影响和已有保护；无法核实来源或适用范围时，不把来源当作确定事实。

**使用示例：** 某函数的复杂度指标超过工具阈值，可据此优先检查分支和失败路径；若这些路径清楚、受项目约束且没有具体维护或正确性成本，指标本身不构成审查发现。
