# Spring Cloud

## Release Train and Starters

Spring Boot 4.2.x needs the Spring Cloud **2026.0.x** release train. Boot 4.0.x and 4.1.x need **2025.1.x** (Oakwood; 4.1 from 2025.1.2); older trains (2025.0.x and below) do not work with Boot 4. Import the BOM; there is no `spring-cloud-starter-parent` any more.

```xml
<dependencyManagement>
  <dependencies>
    <dependency>
      <groupId>org.springframework.cloud</groupId>
      <artifactId>spring-cloud-dependencies</artifactId>
      <version>2026.0.0</version> <!-- use the latest 2026.0.x -->
      <type>pom</type>
      <scope>import</scope>
    </dependency>
  </dependencies>
</dependencyManagement>
```

| Need | Starter |
|------|---------|
| Config client | `spring-cloud-starter-config` |
| Gateway on WebFlux (the example below) | `spring-cloud-starter-gateway-server-webflux` |
| Gateway on Servlet / MVC | `spring-cloud-starter-gateway-server-webmvc` |

Spring Cloud 2025.1 and 2026.0 use Jackson 3 and JSpecify nullability like Boot 4. Gateway properties live under `spring.cloud.gateway.server.webflux.*` (or `...server.webmvc.*`), not directly under `spring.cloud.gateway.*`. The `RouteLocatorBuilder` DSL below is the WebFlux flavor; the MVC flavor defines routes with `RouterFunction<ServerResponse>` and `GatewayRouterFunctions`.

## Spring Cloud Config Server

```java
// Config Server
@SpringBootApplication
  @EnableConfigServer
  public class ConfigServerApplication {
    public static void main(String[] args) {
      SpringApplication.run(ConfigServerApplication.class, args);
    }
  }

// application.yml
server:
port: 8888

  spring:
  cloud:
  config:
  server:
  git:
  uri: https://github.com/example/config-repo
  default-label: main
    search-paths: '{application}'
          # credentials: configure via environment variables
            native:
            search-locations: classpath:/config

            // Config Client
            @SpringBootApplication
            public class ClientApplication {
            public static void main(String[] args) {
              SpringApplication.run(ClientApplication.class, args);
            }
          }

// application.yml (Config Client)
spring:
application:
name: user-service
  config:
import: "configserver:http://localhost:8888"
  cloud:
config:
# credentials: configure via environment variables
  fail-fast: true
  retry:
max-attempts: 6
  initial-interval: 1000
```

## Dynamic Configuration Refresh

```java
@RestController
  @RefreshScope
  public class ConfigController {
    @Value("${app.feature.enabled:false}")
    private boolean featureEnabled;

    @Value("${app.max-connections:100}")
    private int maxConnections;

    @GetMapping("/config")
    public Map<String, Object> getConfig() {
      return Map.of(
        "featureEnabled", featureEnabled,
        "maxConnections", maxConnections
      );
    }
  }

// Refresh configuration via Actuator endpoint:
// POST /actuator/refresh
```

## Service Discovery - Eureka

```java
// Eureka Server
@SpringBootApplication
  @EnableEurekaServer
  public class EurekaServerApplication {
    public static void main(String[] args) {
      SpringApplication.run(EurekaServerApplication.class, args);
    }
  }

// application.yml (Eureka Server)
server:
port: 8761

  eureka:
  instance:
  hostname: localhost
    client:
    register-with-eureka: false
    fetch-registry: false
    service-url:
    defaultZone: http://${eureka.instance.hostname}:${server.port}/eureka/

  // Eureka Client
  @SpringBootApplication
    @EnableDiscoveryClient
    public class UserServiceApplication {
      public static void main(String[] args) {
        SpringApplication.run(UserServiceApplication.class, args);
      }
    }

// application.yml (Eureka Client)
spring:
application:
name: user-service

  eureka:
  client:
  service-url:
    defaultZone: http://localhost:8761/eureka/
  registry-fetch-interval-seconds: 5
    instance:
  prefer-ip-address: true
    lease-renewal-interval-in-seconds: 10
    lease-expiration-duration-in-seconds: 30
```

## Spring Cloud Gateway

```java
@SpringBootApplication
  public class GatewayApplication {
    public static void main(String[] args) {
      SpringApplication.run(GatewayApplication.class, args);
    }

    @Bean
    public RouteLocator customRouteLocator(RouteLocatorBuilder builder) {
      return builder.routes()
        .route("user-service", r -> r
               .path("/api/users/**")
               .filters(f -> f
                        .rewritePath("/api/users/(?<segment>.*)", "/users/${segment}")
                        .addRequestHeader("X-Gateway", "Spring-Cloud-Gateway")
                        .circuitBreaker(config -> config
                                        .setName("userServiceCircuitBreaker")
                                        .setFallbackUri("forward:/fallback/users")
                                       )
                        .retry(config -> config
                               .setRetries(3)
                               .setStatuses(HttpStatus.SERVICE_UNAVAILABLE)
                              )
                       )
               .uri("lb://user-service")
              )
        .route("order-service", r -> r
               .path("/api/orders/**")
               .filters(f -> f
                        .rewritePath("/api/orders/(?<segment>.*)", "/orders/${segment}")
                        .requestRateLimiter(config -> config
                                            .setRateLimiter(redisRateLimiter())
                                            .setKeyResolver(userKeyResolver())
                                           )
                       )
               .uri("lb://order-service")
              )
        .build();
    }

    @Bean
    public RedisRateLimiter redisRateLimiter() {
      return new RedisRateLimiter(10, 20); // replenishRate, burstCapacity
    }

    @Bean
    public KeyResolver userKeyResolver() {
      return exchange -> Mono.justOrEmpty(
        exchange.getRequest().getHeaders().getFirst("X-User-Id")
      ).defaultIfEmpty("anonymous");
    }
  }

// application.yml (Gateway)
spring:
cloud:
gateway:
server:
webflux:
discovery:
locator:
enabled: true
  lower-case-service-id: true
  default-filters:
  - DedupeResponseHeader=Access-Control-Allow-Origin
  globalcors:
cors-configurations:
  '[/**]':
  allowed-origins: "*"
  allowed-methods:
  - GET
  - POST
  - PUT
  - DELETE
  allowed-headers: "*"
```

## Resilience - Retry and Concurrency Limit

Spring Framework 7 ships `@Retryable` and `@ConcurrencyLimit` (package `org.springframework.resilience.annotation`), so no extra dependency is needed. Enable them with `@EnableResilientMethods` on a `@Configuration` class.

```java
@Configuration
  @EnableResilientMethods
  public class ResilienceConfig {
  }

@Service
  public class ExternalApiService {
    private final RestClient restClient;

    public ExternalApiService(RestClient.Builder builder) {
      this.restClient = builder
        .baseUrl("https://api.external.com")
        .build();
    }

    @Retryable(includes = ResourceAccessException.class, maxRetries = 3, delay = 1000, multiplier = 2, maxDelay = 8000)
    @ConcurrencyLimit(10)
    public ExternalData getData(String id) {
      return restClient
        .get()
        .uri("/data/{id}", id)
        .retrieve()
        .body(ExternalData.class);
        }
        }
```

- `maxRetries` counts retries after the first call (total attempts = 1 + `maxRetries`, default 3); the old `max-attempts` of Resilience4j and Spring Retry does not exist here.
- Every exception is retried unless `includes`/`excludes` narrow it. When retries run out, the last exception is rethrown, so handle the fallback in the caller or a `@ControllerAdvice`.
- `@ConcurrencyLimit` caps simultaneous calls, which is useful with virtual threads. It is not a rate limiter over time.
- Spring Retry (`@EnableRetry`, `RetryTemplate` from `org.springframework.retry`) is no longer in Boot's dependency management; use the annotations above.
- Framework 7 has no circuit breaker or time-based rate limiter. Resilience4j's Spring Boot starter has no confirmed Spring Boot 4 release, so check Maven Central and its issue tracker before adding it, and do not generate `@CircuitBreaker`/`@RateLimiter` by default. At the edge, use the Gateway `circuitBreaker` and `requestRateLimiter` filters.

## Load Balancing with Spring Cloud LoadBalancer

```java
@Configuration
@LoadBalancerClient(name = "user-service", configuration = UserServiceLoadBalancerConfig.class)
public class LoadBalancerConfig {
}

@Configuration
public class UserServiceLoadBalancerConfig {

    @Bean
    public ReactorLoadBalancer<ServiceInstance> randomLoadBalancer(
            LoadBalancerClientFactory clientFactory,
            ObjectProvider<LoadBalancerProperties> properties) {
        return new RandomLoadBalancer(
            clientFactory.getLazyProvider("user-service", ServiceInstanceListSupplier.class),
            "user-service"
        );
    }
}

@Service
public class UserClientService {
    private final RestClient restClient;

    public UserClientService(RestClient.Builder builder) {
        this.restClient = builder
            .baseUrl("http://user-service")
            .build();
    }

    public User getUser(Long id) {
        return restClient
            .get()
            .uri("/users/{id}", id)
            .retrieve()
            .body(User.class);
    }
}
```

## Quick reference

| Task | Guide |
|---|---|
| Config Server, refresh, Eureka, Gateway, resilience, load balancing | Use the matching section above |
| Traces, metrics or management endpoints | [Telemetry examples](telemetry-examples.md) |
| Virtual threads, HTTP interfaces, GraalVM or container images | [Runtime and packaging](runtime.md) |
| Config trees, TLS, probes and shutdown | [Kubernetes](kubernetes.md) |
| Kustomize overlays and OpenShift profiles | [Skaffold](skaffold.md) |
