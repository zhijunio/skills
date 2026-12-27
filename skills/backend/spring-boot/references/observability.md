# Observability and performance

Define the operational question first. Then use health probes, metrics, logs, traces, or performance diagnostics to answer it. Prefer the collection pipeline already used by the deployment.

## Health probes and management endpoints

- A liveness probe indicates whether an instance should restart. A readiness probe indicates whether it can receive traffic. Include only dependencies that affect service capability in readiness. If the management port is separate, confirm that probes also check the main service port.
- Expose only the Actuator endpoints you need. Check the management network, endpoint authorization, and `SecurityFilterChain`. Do not expose configuration, environment, or dump endpoints in production.
- Verify health changes during startup, critical dependency failures, and recovery. A dependency failure should affect readiness. It should not cause an unnecessary liveness failure.

Include a health contributor named `upstream` in readiness only when required:

```yaml
management:
  endpoint:
    health:
      probes:
        enabled: true
      group:
        readiness:
          include: "readinessState,upstream"
```

### Release smoke check

Request `/actuator/health` to check a release instance. If Kubernetes probes are enabled, also check liveness and readiness. To verify the artifact version, generate build info with the Spring Boot Maven Plugin and confirm that `/actuator/info` reports the same `build.version`. This endpoint requires `META-INF/build-info.properties` on the classpath.

Expose `info` only when the release process needs it. Restrict the management network and access:

```yaml
management:
  endpoints:
    web:
      exposure:
        include: health,info
```

```sh
curl --fail --silent --show-error http://localhost:8080/actuator/health
curl --fail --silent --show-error http://localhost:8080/actuator/info
```

Do not weaken production endpoint exposure or authorization just to pass a probe.

## Metrics, logs, and traces

- Start with framework metrics for request volume, errors, latency, and resources. Define the unit, meaning, and use of each business metric. Record success metrics only after the business operation commits.
- Keep metric tags low-cardinality, such as operation, normalized route, and outcome. Do not use request IDs, user IDs, full URLs, or exception text. Use aggregatable histograms or SLO buckets for distributed percentiles.
- Add `spring-boot-starter-opentelemetry` to export OpenTelemetry traces over OTLP. Configure `management.opentelemetry.tracing.export.otlp.*` for the existing collector. Do not add tracing dependencies to applications that do not export traces.
- Create outbound clients with Boot-configured `RestClient.Builder` or `WebClient.Builder` to preserve trace propagation. Verify upstream and downstream spans and log correlation across services. Set the sampling rate per environment.
- Reuse `ObservationRegistry` when an operation needs both metrics and traces. Confirm that the collector receives the metrics or traces. Creating an in-process object does not prove export works.

## Diagnose and remeasure performance

- Describe a performance problem with latency distribution, throughput, error rate, or a resource limit. Record data size, concurrency, environment, configuration, and dependency versions as the baseline.
- Use existing metrics and traces to locate a bottleneck before profiling. Use Java Flight Recorder to find CPU hotspots. For heap growth, inspect allocations and object lifetimes. For queues, inspect locks, thread pools, connection pools, and downstream latency. For slow database work, inspect query counts, execution plans, indexes, and transaction lock time.
- Address one confirmed bottleneck per iteration. Remeasure latency, throughput, error rate, and resource use with the same environment and representative end-to-end load. Confirm that the change did not move pressure downstream. A microbenchmark does not replace an application-level load test.
