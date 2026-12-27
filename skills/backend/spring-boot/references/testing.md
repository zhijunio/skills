# Spring Boot testing

Choose test scope by behavior. Unit tests verify business rules. Test slices verify framework boundaries. Integration tests verify full configuration and real dependencies. Lower-level tests cannot prove HTTP filter chains, transaction commits, or database dialect behavior.

## Dependencies and test scope

Boot 4 provides test support by technology module. Add only the dependencies the project uses. Let the Spring Boot BOM manage their versions:

| Purpose | Dependency or entry point |
|---|---|
| JUnit, Mockito, AssertJ | `spring-boot-starter-test` |
| MVC / JPA slices | `spring-boot-starter-webmvc-test` / `spring-boot-starter-data-jpa-test` |
| HTTP client | `spring-boot-resttestclient` (test scope) |
| Testcontainers service connection | `spring-boot-testcontainers` and the database and Jupiter modules |

Common Boot 4 test types are in technology-specific packages: MVC uses `org.springframework.boot.webmvc.test.autoconfigure`, JPA uses `org.springframework.boot.data.jpa.test.autoconfigure`, and JDBC uses `org.springframework.boot.jdbc.test.autoconfigure`. Verify MyBatis-Plus Mappers with integration tests against the target database. Replace beans with `@MockitoBean` or `@MockitoSpyBean`. Add `@AutoConfigureMockMvc` explicitly when using MockMvc.

| Goal | Entry point |
|---|---|
| Business rules and state transitions | JUnit Jupiter with directly constructed objects |
| HTTP routes, validation, exceptions, and filter chains | `@WebMvcTest` |
| JPA mappings and queries | `@DataJpaTest` |
| Full configuration or service collaboration | `@SpringBootTest` |
| Real ports and committed state | `@SpringBootTest` with a random port and an HTTP client |

## Unit and MVC tests

- Assert observable results and side effects. Use a fixed `Clock` or deterministic seed for time and randomness. Stub only the collaborators needed for the current branch.
- Cover important success, failure, and boundary behavior. Use `assertThrowsExactly` when the exact exception type is part of the contract. Write a reproducing test before fixing a defect.
- Put test classes in the same package as production classes. Do not share mutable data between tests or depend on test order.

An MVC slice can verify request validation and the HTTP contract together:

```java
@WebMvcTest(UserController.class)
@Import(ApiSecurityConfig.class)
class UserControllerTest {
	private final MockMvc mockMvc;
	private final JsonMapper jsonMapper;

	@MockitoBean
	private UserService userService;

	@MockitoBean
	private JwtDecoder jwtDecoder;

	UserControllerTest(MockMvc mockMvc, JsonMapper jsonMapper) {
		this.mockMvc = mockMvc;
		this.jsonMapper = jsonMapper;
	}

	@Test
	void rejectsInvalidEmail() throws Exception {
		var body = jsonMapper.writeValueAsString(new RegisterUserRequest("invalid-email"));
		mockMvc.perform(post("/api/users").contentType(MediaType.APPLICATION_JSON).content(body))
			.andExpect(status().isBadRequest())
			.andExpect(jsonPath("$.title").isNotEmpty());
	}
}
```

Assert status, required headers, media types, and stable fields from the contract. Do not assert localized error text. `@WebMvcTest` does not create repositories. Replace only the collaborators required by the controller. Verify real-port behavior with a random-port integration test.

## Authentication and authorization

- Use `jwt()` or `oidcLogin()` to verify permission mapping. Verify token signatures, issuer, audience, expiry, and OAuth callbacks through the real filter chain with test credentials.
- Cover anonymous access, valid identities, invalid credentials, insufficient permissions, and resource ownership. For Bearer APIs, verify authentication failures and authorization denials according to the contract, usually `401` and `403`.
- When browsers send cookies automatically, test requests both with and without a CSRF token. For MFA, cover incomplete and complete authentication, expiry, and replay rejection.
- For deny-by-default filter chains, verify public routes and rejection of undeclared routes and HTTP methods.

## Data and integration tests

Use `@DataJpaTest` to verify JPA mappings and repository queries. Verify MyBatis-Plus Mapper SQL and mappings against the target database. When behavior depends on the dialect, migrations, constraints, locks, or isolation level, use Testcontainers with the same major database version. Do not substitute H2.

```java
@TestConfiguration(proxyBeanMethods = false)
class TestcontainersConfig {
	@Bean
	@ServiceConnection
	PostgreSQLContainer postgres() {
		return new PostgreSQLContainer("postgres:18");
	}
}

@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
@AutoConfigureRestTestClient
@ActiveProfiles("test")
@Import(TestcontainersConfig.class)
class UserApiIntegrationTest {
	private final RestTestClient client;

	UserApiIntegrationTest(RestTestClient client) { this.client = client; }

	@Test
	void createsUser() {
		var email = "user-" + UUID.randomUUID() + "@example.com";
		client.post().uri("/api/users")
			.contentType(MediaType.APPLICATION_JSON)
			.body(new RegisterUserRequest(email))
			.exchange()
			.expectStatus().isCreated()
			.expectBody(RegisterUserResponse.class)
			.value(response -> assertThat(response.email()).isEqualTo(email));
	}
}
```

- Run the real Flyway or Liquibase migrations and keep production schema validation. Do not switch tests to `ddl-auto: create` or `update`.
- Verify transactions, rollbacks, and concurrency through business entry points. Server-side transactions on a random port are independent from the test thread. Check committed data, final state, and side effects.
- Set deadlines for asynchronous tests. Verify request protocols, timeouts, and retries in external service tests. Do not put production credentials in the test profile. Keep containers alive for the Spring contexts that use them.
- In Testcontainers 2, the PostgreSQL module and class are `org.testcontainers:testcontainers-postgresql` and `org.testcontainers.postgresql.PostgreSQLContainer`. Choose the matching Jupiter module and package for the resolved version.

## Database matrix

From the skill repository root, run `python3 -B evals/check_user.py --database postgresql` or use `--database mysql` for the same suite. Each run uses a fresh project and Testcontainers database. The harness verifies the database product, major version and Flyway history. PostgreSQL 18 uses the sample identity migration. MySQL 8.4 starts a separate test-only history with `AUTO_INCREMENT`. Never substitute a test fixture for a migration already deployed.

For a real application use its own migration chain and target server version. Verify both a clean install and an upgrade with representative existing rows.

## Test quality and build verification

- Cover key behavior, rejection paths, data constraints, and authorization boundaries. Coverage can help identify gaps. Bind the project's JaCoCo threshold to the regular build and CI. Set a nonzero threshold for generated projects.
- Use the [owning build](existing-project.md#verify). For Maven builds with Failsafe, confirm that integration tests run at `verify` or in a separate CI step.
- Review reports and distinguish passed, skipped, unselected, and environment-blocked tests. Report unavailable required dependencies. Do not skip them silently. Run architecture tests in the regular build and CI as well. See the [ArchUnit guide](archunit.md).

## WebFlux tests

Use this section only for WebFlux projects. Do not add WebFlux dependencies to an MVC project or mix blocking and reactive access. Verify reactive HTTP contracts with `@WebFluxTest` or `WebTestClient`. Use `@SpringBootTest` for full configuration, real-port, or persistence behavior. Set timeouts for asynchronous assertions.
