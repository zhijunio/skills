# HTTP API implementation

## Controllers and services

- Controllers handle HTTP binding, request validation, response mapping, and delegation to the module's service. Services or business objects handle business validation, authorization, state transitions, and transactions. Controllers do not call data access APIs or declare transactions. They may handle protocol-only operations such as CSRF tokens and session logout.
- Keep HTTP and Servlet types at the controller boundary. Business types must not depend on Spring Web or the Servlet API. Across modules, call only public service interfaces from the target module and use business value objects.
- Use one transaction per business use case. Set `rollbackFor = Exception.class` explicitly for declarative transactions. Coordinate multiple writes in a business service. Flush or commit before checking transaction results, then verify them with a separate query.

## Exception handling

- Every MVC API application must have a global `@RestControllerAdvice` to map framework and cross-module errors consistently. Use Spring `ProblemDetail` for new APIs and preserve existing contracts. Return a generic `500` for unknown exceptions. Log details instead of returning them to clients.
- A module advice should handle only its module's errors and must not overlap with the global handler. Within a controller scope, one exception type must have only one handler. Map business errors from specific database constraints. Do not treat every `DataIntegrityViolationException` as a duplicate key.
- Static checks should cover packages, package marker types, assignable types, and annotation selectors. Check explicit annotation values, inferred handler parameter types, and controller test scan scope. Different scopes may handle the same exception, and parent and child exception types may have separate mappings.
- See [Errors and security](ui-contract.md#errors-and-security) for the error response schema.

```java
@RestControllerAdvice
class UserExceptionHandler {
    @ExceptionHandler(UserNotFoundException.class)
    ProblemDetail userNotFound(UserNotFoundException exception) {
        return ProblemDetail.forStatusAndDetail(HttpStatus.NOT_FOUND, "User was not found");
    }
}
```

## Spring MVC

- Keep the project's media types. Use module-local DTOs when requests or responses must evolve independently from the persistence model. Keep implementation types package-private. Let the global exception handler process validation and business exceptions instead of catching them in controllers.
- Controllers should only map DTOs to business types and return the appropriate HTTP status and headers:

```java
record RegisterUserRequest(@NotBlank @Email String email) {}
record RegisterUserResponse(long id, String email) {}

@RestController
@RequestMapping("/api/users")
class UserController {
    private final UserService userService;

    UserController(UserService userService) {
        this.userService = userService;
    }

    @PostMapping
    ResponseEntity<RegisterUserResponse> register(@Valid @RequestBody RegisterUserRequest request) {
        var user = userService.register(new RegisterUserCmd(request.email()));
        var body = new RegisterUserResponse(user.id(), user.email());
        var location = ServletUriComponentsBuilder.fromCurrentRequestUri()
            .path("/{id}").buildAndExpand(user.id()).toUri();
        return ResponseEntity.created(location).body(body);
    }
}
```

## Outbound HTTP calls

- Use `RestClient` for blocking calls. Do not use `RestTemplate` in new code. Use `WebClient` for reactive flows. Do not mix the two models in one feature.
- Set connection and response timeouts, and map errors consistently. Retry transient failures a limited number of times with backoff that fits the overall call budget. Confirm idempotency before retrying external writes, especially when a timeout leaves the remote result unknown.
- Verify context propagation when using distributed tracing. See [observability](observability.md#metrics-logs-and-traces) for client construction.

## Validation

- Declare request DTO constraints with Jakarta Bean Validation and trigger them with `@Valid`. Add `spring-boot-starter-validation` when needed.
- Map field errors to the established contract and return only client-safe information. Use `ProblemDetail` for new APIs and preserve the existing format for current APIs. Log diagnostic details.

## Jackson

- In a new project, prefer injecting the Jackson 3 `JsonMapper` configured by Spring. Customize it with properties or `JsonMapperBuilderCustomizer`. Define a `JsonMapper` bean only when you must replace it. Check the API for the resolved dependency version and verify serialization.
- Use Jackson 3 databinding types. Annotation packages remain `com.fasterxml.jackson.annotation`. When using Jackson 3 only, architecture tests can forbid Jackson 2 core and databind while allowing the shared annotation package.

## Spring Data pagination

For an existing list, keep its parameters and response shape. Sort ties by a unique key before pagination. Repeat adjacent reads on fixed data with ties across the boundary and check for omissions and duplicates.

- Use a constrained `Pageable` for new pagination APIs. Map sort fields to fixed properties or columns. Do not concatenate client input into SQL. Add a stable secondary sort to break ties. Return `400` for invalid sort fields.
- Annotate controller `Pageable` parameters with springdoc `@ParameterObject` so OpenAPI exposes `page`, `size`, and `sort` as separate parameters. Map the results and wrap the mapped page directly in Spring Data `PagedModel`, for example `return new PagedModel<>(page.map(this::toResponse));`. Do not define a custom paged result or metadata type, expose `Page` or `Slice`, or enable automatic page serialization. See the [UI API contract](ui-contract.md#lists-and-filters) for parameter and response schemas.
- Set `spring.data.web.pageable.max-page-size: 100` in new applications and keep the project default page size. Do not add `@EnableSpringDataWebSupport(pageSerializationMode = VIA_DTO)` to the application class. Constructing `PagedModel` explicitly also avoids duplicate Spring Data web support registration in MVC slice tests.
- In Spring Data 4, `PropertyReferenceException` is in `org.springframework.data.core`. Check the package against the resolved version for older releases. Error responses must not expose stack traces or implementation details.

## API versioning

- Do not put versions in API paths in new projects.
- Use `spring.mvc.apiversion` or configure API versions through `WebMvcConfigurer` and `@GetMapping(version = "...")`. First confirm that the resolved Spring Framework version supports the feature.

## OpenAPI documentation

- Separate documentation endpoints needed for tests from those exposed in deployment. Disable `springdoc.api-docs.enabled` and `springdoc.swagger-ui.enabled` in production when they are not needed. If internal access is required, verify authorization, proxy paths, and access scope.
- Add `springdoc-openapi-starter-webmvc-ui` compatible with the project's Boot version. If you document APIs with JavaDoc, also add `therapi-runtime-javadoc` and `therapi-runtime-javadoc-scribe`, then configure the processor in the Maven Compiler Plugin's `annotationProcessorPaths`. Use versions managed by the project. Merge existing processor paths instead of overwriting them.

## Async execution and scheduling

- Call `@Async` methods through a Spring proxy. Use in-process async work only when it can be lost. Use persistent tasks or reliable messaging when work must survive restarts. Set executor capacity, rejection policy, error visibility, and context propagation.
- Start a new transaction after a thread switch when needed. Verify observability context propagation. Boot auto-configured executors can use `spring.task.execution.propagate-context` when supported by the resolved version. Custom executors can use `ContextPropagatingTaskDecorator`. Propagate security principals through the project's security mechanism.
- `@Scheduled` runs on every instance. Define the time zone, frequency, and overlap policy. Verify multi-instance coordination when a task must run once globally.
- When virtual threads are enabled, Boot auto-configured async executors and schedulers use virtual threads. Scheduler threads are daemon threads. Before creating a custom executor, confirm whether MVC or other integrations depend on the Boot executor. Limit database and downstream concurrency. Monitor pinned threads. Measure throughput, latency, and downstream capacity under real workloads. Virtual threads do not add resource capacity or replace backpressure.
