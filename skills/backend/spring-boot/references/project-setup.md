# Set up a new project

Use this workflow for a new application. For an existing project follow its build and configuration conventions.

## Generate

Use Python 3 with PyYAML, a JDK for the selected Java version, and network access to Spring Initializr. Inspect the requested coordinates, Java version and dependencies before generating. Choose a fresh output path. From the skill directory run

```sh
python3 scripts/scaffold.py --help
python3 scripts/scaffold.py ../platform --artifact-id platform --group-id com.example
```

The defaults are Java 21, the latest stable Boot 4.x offered by Initializr, Maven Wrapper, YAML, MVC, Actuator and springdoc-openapi. Use `--boot-version` for a repeatable build. `--dependencies` replaces the whole list. For relational storage follow the [persistence choices](data.md) and include the target database driver. Configure local services only when needed.

For a requested runnable [user management example](user-example.md), select `--example user`. Keep the default scaffold for other tasks.

## Offline generation

On a connected machine, add `--boot-version 4.2.0 --cache-dir /trusted/starters` to a normal scaffold command. Reuse the same options with `--offline` and a fresh output path. The scaffold checks the Maven coordinates, Java release and Boot parent version before saving the raw archive. A missing or corrupt match stops generation. The checksum detects corruption. Use a trusted cache because starters include executable wrappers. Maven offline builds still need a cached wrapper, plugins and dependencies.

## Inspect and verify

1. Check the actual package, POM and generated resources. The scaffold merges [configuration defaults](../assets/application.yaml) with Initializr values taking precedence. JPA, Docker Compose, springdoc and Actuator sections follow the requested dependencies. For local documentation set `SPRINGDOC_ENABLED=true` in the environment. The [user example](user-example.md#contract-and-concurrency-tests) exposes the JSON specification to admins only and leaves Swagger UI disabled.
2. MVC projects include a [global exception handler](../assets/GlobalExceptionHandler.java). Extend it for [business errors](web.md#exception-handling). Keep framework status codes and verify client-visible errors.
3. Review the generated README, agent guidance and Renovate settings. [Architecture tests](archunit.md) check their presence. Adapt them to project requirements. Use the [Maven guide](maven.md) when adding coverage, formatting or build metadata.
4. Run `./mvnw clean verify` and check [test reports](testing.md#test-quality-and-build-verification). For an application with endpoints exercise the first requested operation. For a bare MVC scaffold with Actuator verify health without inventing a business endpoint.
