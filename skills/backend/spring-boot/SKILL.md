---
name: spring-boot
description: Build, debug, migrate or explain Java 21+ Spring Boot 4 applications, including multi-module refactoring. Covers MVC and OpenAPI, data, security, Spring AI, tests, builds and deployment.
---

# Spring Boot development

## Scope

- **Advice** — Answer without editing or building unless asked. Use only the relevant rules below.
- **Existing project** — [Locate the module and consumers](references/existing-project.md). Reproduce defects first. Preserve its build, persistence, migration history, security and published contracts. Check resolved versions. Upgrade only on request.
- **New project** — [Scaffold](references/project-setup.md) with Java 21, stable Boot 4, Maven Wrapper, MVC and YAML by default. For relational data use JPA or MyBatis-Plus with Flyway. Add the [user demo](references/user-example.md) only on request.
- **Migration** — [Baseline and replay](references/boot-4-migration.md) old clients against the target.

## New code

Follow compatible project conventions. Group by business module, expose service interfaces and business values, and keep implementations and persistence internal. Use constructor injection even in tests, no Lombok or `@Autowired`, and SLF4J `private static final Logger LOG` from `LoggerFactory`.

Validate `@ConfigurationProperties` and use `@Valid` on constrained bodies. For new APIs use global `@RestControllerAdvice`, `ProblemDetail` and Spring Data `PagedModel` (zero-based, default 20, maximum 100). Keep entities, `Page` and `Slice` internal and versions out of new paths.

Keep secrets in deployment configuration and internal errors out of responses. Never edit applied migrations. Validate schema mappings without automatic schema changes in production.

## Read on demand

Start with one relevant section. From the skill directory, `python3 scripts/read_reference.py web` lists headings. Append one or more section IDs to read them, e.g. `python3 scripts/read_reference.py web validation spring-data-pagination`.

- [MVC and clients](references/web.md), [UI contracts](references/ui-contract.md), [server pages](references/server-pages.md), [security](references/security.md)
- [Persistence and races](references/data.md#write-consistency), [cache](references/caching.md), [Spring AI](references/ai.md)
- [Packages](references/code-organization.md), [ArchUnit](references/archunit.md), [tests](references/testing.md), [diagnostics](references/troubleshooting.md)
- [Toolchain](references/mise.md), [Maven](references/maven.md), [runtime](references/runtime.md), [Docker](references/docker.md)
- [Spring Cloud](references/cloud.md), [Kubernetes](references/kubernetes.md), [Skaffold](references/skaffold.md), [observability](references/observability.md), [telemetry examples](references/telemetry-examples.md)

## Local tools

Use the [module inventory](scripts/inspect_project.py) to check an existing application. It uses the [dependency graph](scripts/project_graph.py).
Use the [reference reader](scripts/read_reference.py) for focused lookups.
If Python is unavailable, read the relevant guides and inspect the build files directly.
Run the [scaffold](scripts/scaffold.py) only when the user wants a new project.

## Verify changes

Exercise success and rejection paths. Compare HTTP status, headers and JSON with OpenAPI. Check concurrent writes in a fresh transaction. For deployments test health probes through security and verify build info only when required.

Run the project checks (`./mvnw clean verify` by default). Confirm integration tests ran. Report changes, failures, skips and blocked checks separately.
