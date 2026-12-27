# Local user management example

Use this example only when someone asks for a working reference implementation. The default scaffold stays empty. Never copy the demo database, account policy or initial migration into an existing application.

From the skill directory with Java 21 or newer, Python 3 and PyYAML, choose a new directory and run

```sh
python3 scripts/scaffold.py ../accounts --artifact-id accounts --group-id dev.sample --example user
cd ../accounts
./mvnw clean verify
```

This command downloads a starter from Initializr. Use `--boot-version` to target a specific available release. For a cached starter follow [offline generation](project-setup.md#offline-generation). The example selects its own dependencies, so `--dependencies` is mutually exclusive. The generated sources follow the requested package. Start the demo locally with `./mvnw spring-boot:run`. It binds to loopback and uses an in-memory H2 database that resets on shutdown. Flyway creates the table and Hibernate validates it.

## Follow one request

1. [Controller](../assets/user-example/main/user/UserController.java) validates the HTTP request and maps it to a [service command](../assets/user-example/main/user/UserService.java). List queries support `q`, `enabled`, zero-based `page`, `size` from 1 to 100 and a single `sort` such as `email,desc`. An ID tie-breaker stabilizes equal sort values.
2. [Service](../assets/user-example/main/user/UserServiceImpl.java) owns the transaction and calls the [repository](../assets/user-example/main/user/UserRepository.java). [Entity](../assets/user-example/main/user/UserEntity.java) checks the submitted version, and JPA checks for concurrent updates on flush. The [migration](../assets/user-example/V1__create_users.sql) enforces unique normalized emails. Check constraint naming and locking on the actual production database.
3. [Module advice](../assets/user-example/main/user/UserExceptionHandler.java) maps missing users to 404 and stale writes or duplicate email to 409. The global advice handles framework errors.
4. [API tests](../assets/user-example/test/user/UserApiTests.java) run MockMvc through the real filter chain with test identities. They exercise the migration, binding, validation, authorization, pagination, conflicts and committed state.

For updates send a JSON boolean for `enabled` and a nonnegative integer for `version`. The example rejects string coercion, numeric booleans and fractional versions with 400 before writing. A valid but stale version returns 409. These Jackson settings apply only to the optional user example.

## Local access

For `GET /api/users`, send each of `q`, `enabled`, `page`, `size` and `sort` at most once. Use decimal digits for pagination. Omitted or empty `page` and `size` default to 0 and 20. Send `sort=email,asc` as one value. Spring accepts `size[]=7` as an alias for `size=7`. Combining both counts as a duplicate. Repeated parameters, nondecimal pagination and NUL in search text return 400 before the database query.

Paths below are relative to the application. With `server.servlet.context-path=/tenant/console`, create at `POST /tenant/console/api/users`. A successful response returns 201 and a Location such as `/tenant/console/api/users/1`. Follow that path directly on the same origin. Do not prepend the context again.

[Security configuration](../assets/user-example/main/config/ApiSecurityConfig.java) leaves health probes public. No login exists by default. To try HTTP Basic locally, supply a Spring `{bcrypt}`-prefixed password hash for the local admin through the `DEMO_ADMIN_PASSWORD_HASH` environment variable. Keep credentials out of source, arguments and logs. CSRF protection applies to writes. An authenticated admin can request [the CSRF token](../assets/user-example/main/config/CsrfController.java) with `GET /api/csrf`. Keep the session cookie in memory and send the returned token in the indicated header with the same session on writes. The supplied tests exercise that round trip. The [HTTP test](../assets/user-example/test/user/UserHttpTests.java) also runs an embedded server. An anonymous read gets a 401 challenge. A write missing its CSRF token gets 403 without a challenge. The [entity test](../assets/user-example/test/user/UserEntityTests.java) covers email normalization. Addresses must fit 254 characters and the local part must fit 64 before and after lowercasing. Both create and update reject oversized values with 400. The reader role is demonstrated with a test identity only.

Adapt the use case and public contract to the target project. The example does not provision production identity, database or deployment infrastructure.

## Contract and concurrency tests

The API specification is disabled by default. With `SPRINGDOC_ENABLED=true`, only an authenticated admin can read `GET /v3/api-docs`. Swagger UI stays disabled. Keep the generated specification local when testing and avoid logging authentication or CSRF material.

- [Contract tests](../assets/user-example/test/user/UserContractTests.java) read the live specification through the filter chain. They match the create response and Location header, pagination fields, allowed sorts, duplicate-email problem and access rules against the API.
- [Concurrency tests](../assets/user-example/test/user/UserConcurrencyTests.java) coordinate two writers. Duplicate registrations must leave one row. Two transactions reading one version must yield one successful update and one optimistic lock failure. Verify the winner and version after both finish.

To repeat just these checks from the generated project, run `./mvnw test -Dtest=UserContractTests,UserConcurrencyTests`. The default build uses H2. The skill repository also tests [PostgreSQL and MySQL](testing.md#database-matrix) in disposable containers.
