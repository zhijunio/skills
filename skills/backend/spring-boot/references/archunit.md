# Architecture tests with ArchUnit

Use ArchUnit to enforce architecture rules in a Spring Boot application.

## Add the Taikai dependency

Taikai extends ArchUnit with a set of predefined rules that you can configure for different technologies.

Add this dependency:

```xml
<properties>
    <taikai.version>3.0.0</taikai.version>
</properties>

<dependencies>
    <dependency>
        <groupId>com.enofex</groupId>
        <artifactId>taikai</artifactId>
        <version>${taikai.version}</version>
        <scope>test</scope>
    </dependency>
</dependencies>
```

## Write the ArchUnit test

See the complete template in [`assets/ArchUnitTests.java`](../assets/ArchUnitTests.java). When you generate a project with the skill scaffold, it copies the template into the matching test package and replaces `{packageName}` with the resolved Java base package. This also works with a custom `--package-name` or a non-default `--group-id`. `{appName}` is a separate configuration-template placeholder for the application name. When you copy the ArchUnit template by hand, replace `{packageName}` with the Java package and adjust the Taikai `RequiredFiles` list as needed. The scaffold also adds the Taikai test dependency and these service registration files.

Create `src/test/resources/META-INF/services/com.enofex.taikai.checks.spi.TaikaiCheck` with this content:

com.enofex.taikai.checks.RequiredFilesCheck

Create `src/test/resources/META-INF/services/com.enofex.taikai.exports.spi.TaikaiExport` with this content:

com.enofex.taikai.exports.MetricsMarkdownExport

## Boundaries to verify

The controller rule checks Spring Data repository types, Spring repository stereotypes and MyBatis mapper types. It also reserves the suffixes `Repository` and `Mapper` for application classes and for interfaces in any package, including external mapper interfaces registered by scanning. External concrete classes such as Jackson's `JsonMapper` do not match the naming rule.

- A controller can map a page internally. Mapped handler return types, including generic wrappers, must keep entities and Spring Data pages out of the HTTP contract. Verify serialized DTO fields in MVC tests as well.
- Other modules may depend on public service interfaces. A concrete `@Service` implementation belongs to its own module. Keep persistence types there too.
- Check for global advice once REST controllers exist. The scaffold supplies the default MVC advice. For a custom non-MVC build, keep MVC dependencies out of the project.
- Keep entity types out of mapped handler parameters, including collections. Validate nested request DTO fields with separate binding tests.
- Keep Spring Web, Spring HTTP and Servlet dependencies outside services. Bind application settings at the configuration boundary instead of calling `System.getenv` from services.
- Scoped advice with package, type or annotation selectors cannot replace global advice. Use a directly annotated, unscoped `@RestControllerAdvice` for the application.
- Taikai checks package cycles. The regression suite exercises a cycle between two feature packages.
