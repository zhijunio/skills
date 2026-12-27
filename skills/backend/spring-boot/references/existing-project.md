# Change an existing application

Start at the affected endpoint, job or failing test. For an unfamiliar repository, run the optional read-only inventory from the skill directory with the application root as its argument.

```sh
python3 scripts/inspect_project.py /path/to/application --impact orders/src/main/java/example/Order.java
```

Omit `--impact` for an inventory. Pass a root-relative file or module for the nearest build, its direct dependencies and direct and transitive consumers. Match Maven projects by unique group and artifact, Gradle by literal `project(":path")` and conventional directories. The scanner follows direct `libs.*` library aliases in the nearest build's default catalog. It reports candidate controllers, advice, security and HTTP tests. It does not execute wrappers, resolve dependencies or read application configuration. Profiles, parent or BOM changes, bundles, custom catalogs, remapped projects, dynamic build logic and composite builds need manual verification. Treat a nonempty `unparsed_builds` list as an incomplete graph. An empty result means unknown. Confirm the owning module, active build and resolved versions from the project.

## Match the change to the module

| Evidence | Preserve | Check |
|---|---|---|
| Root aggregator or Gradle settings | Existing wrapper, parent or platform, shared plugin versions | Identify the owning subproject and consumers of its public types. Do not infer a module's stack from a sibling. |
| Lombok, Kotlin or generated sources | Existing idioms and annotation processors | Edit the source of generated code. Avoid unrelated constructor or DTO conversions. |
| MyBatis-Plus, JDBC or JPA | Existing mapper or repository boundary, transaction manager and migration history | Reproduce the failing query. Check ordering, row counts and constraints on the target dialect. |
| Custom response envelope, advice or security chain | Published parameter names, page numbering, error fields and access rules | Trace the serialized response through global advice. Add assertions at the HTTP boundary before changing implementation. |

For example, when equal sort keys make pages unstable, add a unique secondary order before applying the limit. Keep an existing `{items,total}` envelope and page origin. Verify adjacent pages under a fixed dataset in both directions.

## Refactor across modules

Pin a failing behavior or characterize a working example before moving code. Record public signatures, HTTP payloads and database side effects. Check the inferred edges against the actual reactor or Gradle dependencies and search callers outside the build. Preserve the old entry point while migrating consumers if they cannot move together. Keep transaction boundaries, component scanning and mapper discovery intact. Separate structural changes from schema and API changes.

## Verify

Start with the affected module. For a Maven reactor, use the project's equivalent of `./mvnw -pl :orders -am verify`. For Gradle, use the actual task path such as `./gradlew :orders:check`. Confirm what each task executes, especially integration tests. Repeat the baseline on the same inputs. Exercise direct consumers first, then transitive consumers for changed contracts. Include upstream dependencies when selecting Maven modules. Run the repository's full verification for behavior changes. Describe pre-existing failures separately. For an explicit upgrade, use the [migration guide](boot-4-migration.md).
