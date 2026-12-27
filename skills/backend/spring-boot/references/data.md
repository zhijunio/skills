# Persistence and databases

For new relational applications choose Spring Data JPA or MyBatis-Plus with Flyway. Keep one persistence stack per application. For [existing projects](existing-project.md), preserve the current technology, including JDBC, unless a migration is requested.

Keep repositories, mappers and entities in their owning modules. Share business values through public service interfaces.

## Write consistency

- Define the invariant and the transaction boundary in the owning service. For uniqueness, enforce a database constraint and translate only that specific violation. A preflight query can race with another writer.
- For stale writes, check the version or affected row count. Test two writers against the same original state and verify the committed outcome in an independent transaction.
- For retried creation, scope an idempotency key to the caller and operation. Persist the request fingerprint and result atomically with the write. Reject reuse with a different payload. Test both concurrent duplicates and a retry after a lost response.
- A database rollback cannot undo an external call. When delivery must survive a crash, persist an outbox entry in the same transaction and handle duplicate delivery at the consumer. Reconcile ambiguous remote outcomes before retrying.

## Spring Data JPA

- Choose entities, projections, or paged results for each use case. Use `Page` when you need a total count. Use `Slice` when you only need to know whether more data exists. Verify the SQL and row counts for pagination and relationship loading.
- Disable SQL output in production. Add auditing, optimistic locking, and value objects when the business needs them. Use a trusted principal or explicit background identity to record the actor.
- Put transactions on service methods that coordinate business writes. Make tests flush or commit when they verify constraints or committed results.

```java
@Entity
@Table(name = "\"user\"")
class UserEntity {
	@Id
	@GeneratedValue(strategy = GenerationType.IDENTITY)
	private Long id;

	@Column(nullable = false, length = 320)
	private String email;

	@Version
	private Long version;

	protected UserEntity() {}
	UserEntity(String email) { this.email = email; }
	Long id() { return id; }
	String email() { return email; }
}

interface UserRepository extends JpaRepository<UserEntity, Long> {
	Optional<UserEntity> findByEmail(String email);
}

interface UserService {
	UserResult register(RegisterUserCmd command);
	UserResult find(long id);
}

@Service
class UserServiceImpl implements UserService {
	private final UserRepository repository;

	UserService(UserRepository repository) { this.repository = repository; }

	@Transactional
	UserResult register(RegisterUserCmd command) {
		var user = repository.saveAndFlush(new UserEntity(command.email()));
		return new UserResult(user.id(), user.email());
	}

	@Transactional(readOnly = true)
	UserResult find(long id) {
		var user = repository.findById(id)
			.orElseThrow(() -> new UserNotFoundException(id));
		return new UserResult(user.id(), user.email());
	}
}
```

The Java example omits imports. These types belong to the same `user` module. Make `UserService` public only when another module needs it.

## MyBatis-Plus

The following code implements the same business service with MyBatis-Plus. Use it instead of the JPA implementation. Do not maintain both persistence implementations in the same application.

- Use `BaseMapper` for basic CRUD. Create a new Wrapper for each conditional query and bind values as parameters. Map dynamic sort columns and directions from fixed values.
- For optimistic locking, use the MyBatis-Plus `@Version` annotation and enable its interceptor. Do not put JPA's `jakarta.persistence.Version` annotation on a MyBatis-Plus entity.
- `Page.current` is one-based. Convert from a zero-based API page number before calling the Mapper. Map the response to the API contract.
- For Boot 4, use `mybatis-plus-spring-boot4-starter`. SQL parser plugins for pagination also require the matching `mybatis-plus-jsqlparser` module starting with MyBatis-Plus 3.5.9. Check dependencies against the resolved version.
- Do not define database foreign keys. Prefer single-table queries. Explain complex SQL and verify it against the target database.

`user` is a reserved word in some databases. The annotation below quotes the table name for PostgreSQL. Use the quoting syntax for other database dialects and verify the generated SQL.

```java
@TableName("\"user\"")
class UserEntity {
	@TableId(type = IdType.IDENTITY)
	private Long id;
	private String email;
	@Version
	private Integer version;

	protected UserEntity() {}
	UserEntity(String email) { this.email = email; }
	Long getId() { return id; }
	String getEmail() { return email; }
}

interface UserMapper extends BaseMapper<UserEntity> {}

@Service
class UserServiceImpl implements UserService {
	private final UserMapper mapper;

	UserService(UserMapper mapper) { this.mapper = mapper; }

	@Transactional
	UserResult register(RegisterUserCmd command) {
		var user = new UserEntity(command.email());
		mapper.insert(user);
		return new UserResult(user.getId(), user.getEmail());
	}

	@Transactional(readOnly = true)
	UserResult find(long id) {
		var user = mapper.selectById(id);
		if (user == null) throw new UserNotFoundException(id);
		return new UserResult(user.getId(), user.getEmail());
	}
}
```

Whether you need to add `@Mapper` explicitly depends on the Mapper scan configuration. Verify inserts, queries, and pagination against the target database. Do not concatenate user input, sort columns, or other SQL identifiers.

## Existing JDBC projects

Keep SQL, parameter binding, and result mapping together. Map dynamic column names and sort orders from fixed values. Check affected row counts when you need to know whether an update succeeded. Verify the dialect, transactions, and final state against the target database.

## Databases and migrations

- Use singular table names in a new project. Name the account table `user`. Quote names that are reserved words in the selected dialect. Do not repeat the table name as a prefix in column names.
- Enforce required rules such as uniqueness with database constraints. Add indexes based on actual queries and execution plans. Choose unique constraints, conditional updates, or locks for concurrent writes according to business semantics.
- Use Flyway or the project's existing Liquibase setup to manage the schema. Evolve deployed Flyway migrations with new scripts. Run migrations against the target database and verify the upgrade path for existing data.
- Choose the database engine, version, and driver for the deployment environment. Verify behavior against the target database version when code depends on its dialect, constraints, locks, or concurrency semantics.

Example migration for the PostgreSQL `user` table:

```sql
CREATE TABLE "user" (
	id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
	email VARCHAR(320) NOT NULL,
	version BIGINT NOT NULL DEFAULT 0,
	CONSTRAINT uk_user_email UNIQUE (email)
);
```
