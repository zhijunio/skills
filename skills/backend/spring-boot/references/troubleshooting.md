# Diagnose a Spring Boot failure

Capture the smallest reproducible request or failing test, expected outcome, resolved versions and first actionable cause. Redact credentials and personal data. Keep the reproduction and rerun it after the smallest relevant change. For a question, describe these checks without executing them.

| Symptom | Evidence to collect | Narrow the cause and verify |
|---|---|---|
| Initializr download stops | Which request failed, HTTP status or transport exception, whether a target was published | The scaffold retries a temporary TLS EOF, truncated body, reset or timeout once. A rejected request or certificate error needs a configuration fix. Keep TLS verification enabled. |
| Build hangs before compilation | Ask for the redacted first resolution error, target BOM coordinates, Wrapper and JVM versions | Separate Wrapper download, parent/BOM resolution and plugin resolution. Use offline mode only with a populated cache. Retry the original build after restoring repository access. Report a cached fallback separately. It cannot verify the requested version. |
| Startup fails | First failing bean, nested cause, active profiles, condition report | Check component scan, ambiguous candidates and missing configuration. For a cycle, trace dependencies to the business owner. Verify a complete context load with the intended profile. |
| 401 or 403 | Matching filter chain, method, path, principal, authorities, CSRF result | Compare anonymous, authenticated without permission and permitted calls. For browser writes check CSRF independently. Keep the actual chain active. |
| Unexpected JSON or validation errors | Sanitized body, content type, response and field paths | Compare the resolved Jackson mapper, request DTO and published schema. Reproduce through MVC with valid, missing and malformed values. |
| Rollback or stale data surprises | Call path through the proxy, transaction manager, propagation, exception type | Check self-invocation and catch blocks. Verify rollback or commit with a fresh transaction. For concurrency use independent transactions and observe the final row version. |
| Excess SQL or pool exhaustion | Query count at two page sizes, checkout duration, active and pending connections, transaction duration | Distinguish N+1 fetches, blocked SQL and remote calls within a transaction. Compare query counts, timeouts and throughput at the same workload. |
| CPU, memory or thread pressure | Time window, thread samples, allocations, GC pauses, request latency | Correlate a hot stack or retained objects with a workload. Confirm the change under the same load. Treat diagnostic captures as sensitive. |

Use [tests](testing.md), [observability](observability.md) or [data](data.md) for the relevant check. Report what was reproduced, the cause supported by evidence, the regression test, and remaining uncertainty.
