# Spring Boot 3 and 4 migration guide

Before changing dependencies, [identify the owning build](existing-project.md), capture the current dependency graph and run a baseline. Record the Boot, Framework, Security, JDK, database and plugin versions actually in use.

## Main differences

| Area | Boot 3 | Boot 4 |
|---|---|---|
| Baseline | Spring Framework 6. Confirm Java and dependency requirements for the specific Boot minor version. | Spring Framework 7. Confirm Java and dependency requirements for the target Boot minor version. |
| Starters | `web`, `aop`, and `oauth2-*`. Migration tools are often separate dependencies. | Starters are split by function: `webmvc`, `aspectj`, `security-oauth2-*`, and `starter-flyway` or `starter-liquibase`. |
| Testing | Commonly uses `spring-boot-starter-test`. | Add `spring-boot-starter-<technology>-test` for each technology. Use `spring-boot-starter-test-classic` during migration if needed. Test packages are also split by technology module. |
| Test doubles | `@MockBean`, `@SpyBean`. | `@MockitoBean`, `@MockitoSpyBean`. |
| JSON | Jackson 2 with `ObjectMapper` and `com.fasterxml.jackson`. | Jackson 3 by default, with `JsonMapper` and `tools.jackson`. Annotations remain in `com.fasterxml.jackson.annotation`. |
| OpenAPI | Use springdoc-openapi 2.x. | Use springdoc-openapi 3.x compatible with the target Boot minor version. Also check Swagger annotations, generated schemas, and Jackson integration. |
| MyBatis-Plus | Use `mybatis-plus-spring-boot3-starter` and its matching test starter. | Use `mybatis-plus-spring-boot4-starter` and its matching test starter. Boot 4 support requires MyBatis-Plus 3.5.13 or later. |
| Custom starters | Follow Boot 3 modules and auto-configuration conventions. | Check module dependencies, package names, and `AutoConfiguration.imports`. Prefer separate releases when supporting both generations. |

The table lists only the main differences. During migration, verify properties, plugins, APIs, and third-party dependencies against the official guide for the target Boot minor version.

## Migration steps

1. Pin the target Boot minor version and JDK. Confirm that all third-party libraries, build plugins, and deployment environments support them.
2. Read the official migration guide and release notes for each version in the upgrade path. Record changes to properties, APIs, package names, and dependencies.
3. Update the Boot BOM or plugin version. Add production and test starters explicitly by module. Remove obsolete transitive dependencies and classic migration starters.
4. Fix compilation errors and check runtime configuration, especially Spring Boot test types, Jackson mappers, auto-configuration, and management endpoints.
5. Run a clean build, relevant tests, and full verification. Check results with the [testing guide](testing.md#test-quality-and-build-verification). Compilation alone does not prove runtime compatibility.
6. Verify database migrations, JSON contracts, security filter chains, health probes, and external integrations. Retire temporary upgrade helpers once verification passes. Keep the application’s database migration tool.

In your report, state the current and target resolved versions, the official guides you checked, and the checks you ran. Mark checks that were not run or were blocked by the environment. Do not report them as passed.

## Verify existing HTTP clients

Start from the [official Boot 4 migration guide](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide) and check the release notes for the target minor. Keep the JDK, client requests and fixture data stable while changing the framework. Capture baseline responses before upgrading dependencies. [Compare published versions](ui-contract.md#compare-published-versions) and verify the same clients against the upgraded service.

The skill repository's `evals/check_migration.py` demonstrates this with an isolated MVC fixture. It does not migrate the caller's repository or verify production database, identity or deployment behavior.
