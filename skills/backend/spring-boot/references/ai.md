# Spring AI

Spring AI 2.1 targets Spring Boot 4.2. Spring AI 2.0.x targets Boot 4.0 and 4.1. Check the [official documentation](https://docs.spring.io/spring-ai/reference/) for the project's version. Add dependencies only when the application needs models, embeddings, vector stores, or MCP.

## Dependencies and configuration

Use the BOM to manage versions. Add the `spring-ai-starter-model-<provider>` starter for the provider you use:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>
<dependencies>
    <dependency>
        <groupId>org.springframework.ai</groupId>
        <artifactId>spring-ai-starter-model-openai</artifactId>
    </dependency>
</dependencies>
```

Read API keys from environment variables or a secrets manager. Do not commit them to the repository. Check the provider documentation for model properties:

```yaml
spring:
  ai:
    openai:
      api-key: ${OPENAI_API_KEY}
```

## ChatClient

Inject the auto-configured `ChatClient.Builder` through the constructor to retain observability and customizers. Do not bypass auto-configuration with `ChatClient.create(...)` or `ChatClient.builder(chatModel)` in application code.

```java
@Service
class AssistantService {
    private final ChatClient chatClient;

    AssistantService(ChatClient.Builder builder) {
        this.chatClient = builder.defaultSystem("Answer product questions.").build();
    }

    String ask(String question) {
        return chatClient.prompt().user(question).call().content();
    }
}
```

Map structured output to records with `entity()`. Treat model output as untrusted input. Validate business rules and authorization before using it. Starting with Spring AI 2.0, non-chat model properties no longer use the `.options` level. For example, use `spring.ai.openai.embedding.model`. `stream().content()` returns `Flux<String>` and requires WebFlux. Keep regular MVC requests on blocking `call()` and do not mix the two call styles.

## Tool calls

The model selects a tool and supplies its parameters. The application executes the tool. Describe each tool clearly. Validate its parameters, current user's permissions, tenant, and business state in the tool method.

```java
@Component
class OrderTools {
    private final OrderService orderService;

    OrderTools(OrderService orderService) {
        this.orderService = orderService;
    }

    @Tool(description = "Get an order status by ID")
    String orderStatus(@ToolParam(description = "Order ID") Long orderId) {
        return orderService.status(orderId);
    }
}
```

Expose tools with `.tools(orderTools)` on the relevant call. Register only safe, read-only operations by default. Provide side-effecting tools only on calls that need them. Validate model-supplied parameters again. Exception messages must not contain secrets, personal data, or stack traces because tool errors may be returned to the model.

## RAG and session memory

RAG retrieves relevant documents from a vector store and adds the results to the model context. Add `spring-ai-vector-store-advisor` or `spring-ai-rag` as needed, along with the matching vector store module. Ingest documents in a startup task or background job, not on the request path.

```java
var advisor = QuestionAnswerAdvisor.builder(vectorStore)
        .searchRequest(SearchRequest.builder().similarityThreshold(0.8d).topK(6).build())
        .build();

String answer = chatClient.prompt().advisors(advisor).user(question).call().content();
```

Build multi-tenant retrieval filters on the server from the authenticated user, and verify tenant isolation. Do not use request content directly as a tenant or authorization filter.

Use the Session API in new Spring AI 2.1 applications. `ChatMemory` and `MessageChatMemoryAdvisor` are deprecated. Persist sessions with `spring-ai-starter-model-session-jdbc`. Pass a session ID to every call, and verify on the server that it belongs to the current user. When using Flyway, include the session schema in migrations and set `spring.ai.session.repository.jdbc.initialize-schema` to `never`. Use `InMemorySessionRepository` only in tests and demos.

```java
@Service
class ConversationService {
    private final ChatClient chatClient;

    ConversationService(ChatClient.Builder builder, SessionService sessions) {
        this.chatClient = builder.defaultAdvisors(SessionAdvisors.builder(sessions).build()).build();
    }

    String ask(String sessionId, String question) {
        return chatClient.prompt().user(question)
                .advisors(SessionAdvisors.session(sessionId)).call().content();
    }
}
```

## MCP

Add the MCP server starter for WebMVC, WebFlux, or STDIO according to the transport. Configure Streamable HTTP explicitly for HTTP servers:

```yaml
spring:
  ai:
    mcp:
      server:
        protocol: STREAMABLE
```

SSE is deprecated. MCP HTTP transport does not provide authentication, authorization, or `Origin` validation. The default endpoint is `POST /mcp`, where clients can call registered tools. Before deployment, secure the endpoint with Spring Security or an equivalent layer. Validate origins and client permissions. Consider DNS rebinding risks even when the server listens only on localhost. Each tool must still check user authorization.

## Testing and migration

- Do not call a real model or require an API key in default tests. Test prompt assembly, tool methods, and controllers separately. Replace `ChatModel` when needed.
- Verify vector store dialect, index, and filtering behavior with Testcontainers for the matching database. Do not substitute H2.
- Run real-model evaluations in a separate profile. Do not run them without credentials.
- When upgrading from Spring AI 1.x, replace `FunctionCallback` and `functions(...)` with `ToolCallback` and `tools(...)`. Replace `spring-ai-advisors-vector-store` with `spring-ai-vector-store-advisor`. Check the [official upgrade notes](https://docs.spring.io/spring-ai/reference/upgrade-notes.html) for other API changes.
- Spring AI 2.0 migrated to Jackson 3. Use `tools.jackson` for databinding types and keep annotations in `com.fasterxml.jackson.annotation`. When upgrading to 2.1, migrate deprecated `ChatMemory` to the [Session API](https://docs.spring.io/spring-ai/reference/api/session.html).
