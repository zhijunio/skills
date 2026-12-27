# mise toolchain and tasks

Use mise in a new project to pin Java and provide common tasks. Keep an existing project's toolchain. Do not replace it just to use mise.

## Project tasks

Tasks should call the Wrapper or Docker Compose instead of reimplementing build logic. Choose tasks that match the project workflow:

```toml
[tasks.test]
description = "Run tests"
run = "./mvnw test"

[tasks.verify]
description = "Run full verification"
run = "./mvnw verify"

[tasks.format]
description = "Format Java"
run = "./mvnw spotless:apply"

[tasks.dev]
description = "Run the application"
depends = ["db-up"]
run = "./mvnw spring-boot:run"

[tasks.db-up]
description = "Start local services"
run = "docker compose up -d --wait"

[tasks.db-down]
description = "Stop local services"
run = "docker compose down"
```
