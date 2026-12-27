# Spring Boot

适用于 Java 21 及以上版本的 Spring Boot 4 项目。迁入版本为 zhijunio 维护的 1.0.7。

## 常用请求

- `$spring-boot 检查订单接口的参数校验和异常响应，只列问题。`
- `$spring-boot 分析修改 Maven 多模块项目的公共接口会影响哪些调用方。`
- `$spring-boot 规划从 Spring Boot 3 升级到 4，列出兼容性风险和验证方法。`

## 本地工具

在技能目录中运行以下命令。前两条只读取资料和项目文件，第三条显示新项目生成器的参数。

```sh
python3 -B scripts/read_reference.py web validation
python3 -B scripts/inspect_project.py /path/to/application
python3 -B scripts/scaffold.py --help
```

生成项目需要 Python 3.9 及以上版本和 PyYAML 6。参见[新项目指南](references/project-setup.md)。
处理现有项目时，先看[模块与调用方分析](references/existing-project.md)。静态分析结果需要用实际构建和测试确认。

原技能名为 `zhijun-spring-boot`。场景名仍为 `spring-boot-4`。第三方来源和许可见 [LICENSE](LICENSE)。
