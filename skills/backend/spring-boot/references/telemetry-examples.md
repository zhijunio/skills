# Telemetry configuration examples

## Distributed Tracing - Micrometer + OpenTelemetry

### OTLP Exporter (Preferred)

```yaml
# application.yml - OpenTelemetry Protocol
management:
  tracing:
    sampling:
      probability: 1.0
  opentelemetry:
    tracing:
      export:
        otlp:
          endpoint: http://localhost:4318/v1/traces

logging:
  pattern:
    level: "%5p [${spring.application.name:},%X{traceId:-},%X{spanId:-}]"
```

```xml
<!-- pom.xml: one starter replaces micrometer-tracing-bridge-otel + opentelemetry-exporter-otlp -->
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-opentelemetry</artifactId>
</dependency>
```

- Configure tracing under `management.opentelemetry.tracing.export.otlp.*`; do not use `management.otlp.tracing.endpoint`.
- `management.tracing.sampling.probability` still applies; the default samples only 10% of requests.
- `management.opentelemetry.tracing.sampler` picks the OpenTelemetry sampler (default `parent-based-trace-id-ratio`).

### Zipkin Exporter (Removed in 4.2)

The OpenTelemetry-to-Zipkin auto-configuration was deprecated and is removed in Spring Boot 4.2. Prefer OTLP (Zipkin and Jaeger accept it). If Zipkin is required, use Brave:

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-zipkin</artifactId>
</dependency>
```

```yaml
management:
  tracing:
    export:
      zipkin:
        endpoint: http://localhost:9411/api/v2/spans
```

### Custom Spans with Observation API

```java
@Service
public class OrderService {
    private final ObservationRegistry observationRegistry;
    private final OrderRepository orderRepository;

    public OrderService(ObservationRegistry observationRegistry, OrderRepository orderRepository) {
        this.observationRegistry = observationRegistry;
        this.orderRepository = orderRepository;
    }

    public Order processOrder(OrderRequest request) {
        return Observation.createNotStarted("order.process", observationRegistry)
            .lowCardinalityKeyValue("order.type", request.type())
            .observe(() -> {
                Order order = createOrder(request);
                return order;
            });
    }
}
```

## Health Checks, Actuator & Prometheus

```xml
<!-- pom.xml - Prometheus metrics endpoint -->
<dependency>
    <groupId>io.micrometer</groupId>
    <artifactId>micrometer-registry-prometheus</artifactId>
</dependency>
```

```yaml
# application.yml
management:
  endpoints:
    web:
      exposure:
        include: health,metrics,prometheus
  endpoint:
    health:
      show-components: when-authorized
      show-details: when-authorized # details (host names, versions) only with a token
      probes:
        enabled: true
      group:
        readiness:
          include: readinessState,db
  health:
    livenessState:
      enabled: true
    readinessState:
      enabled: true
  metrics:
    tags:
      application: ${spring.application.name}
```

Use the [probe and release checks](observability.md) for the target environment. Include a database in readiness only when the application requires it to serve traffic. Keep metrics behind the management access policy. Enable build information only for an explicit release requirement.

```java
@Component
public class CustomHealthIndicator implements HealthIndicator {

    @Override
    public Health health() {
        boolean serviceUp = checkExternalService();

        if (serviceUp) {
            return Health.up()
                .withDetail("externalService", "Available")
                .withDetail("timestamp", LocalDateTime.now())
                .build();
        } else {
            return Health.down()
                .withDetail("externalService", "Unavailable")
                .withDetail("error", "Connection timeout")
                .build();
        }
    }

    private boolean checkExternalService() {
        // Check external dependency
        return true;
    }
}
```
