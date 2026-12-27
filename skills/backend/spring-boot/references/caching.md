# Application caching

Cache data that is read often, costs a lot to retrieve, and can be briefly stale. Measure read frequency, hit rate, and data changes before adding a cache. The database or authoritative service remains the source of truth.

## Choose and configure a cache

- Spring Cache provides a method-level abstraction. It does not decide whether a use case should be cached. Add `spring-boot-starter-cache` when needed. Do not annotate every service method by default.
- A single instance can use a bounded local cache with expiration, such as Caffeine. Consider Redis when multiple instances need shared entries or centralized invalidation. Evaluate latency, availability, and serialization cost. Confirm which provider is active. Do not use a simple in-memory provider as a production cache.
- Use `@Cacheable` to read and populate entries, `@CacheEvict` to invalidate them, and `@CachePut` to invoke a method and update an entry. Spring proxies apply these annotations. Calls within the same class do not trigger cache interception.

## Keys, expiration, and consistency

- Include every result dimension in the cache key, such as tenant, resource ID, locale, and permission scope. Authorize before reading the cache or include the access scope in the key to prevent cross-user or cross-tenant leaks. Do not put credentials, personal data, or mutable objects in keys.
- Set a capacity and TTL for every cache. A TTL limits staleness. It does not guarantee fresh data. Choose a short TTL for negative caching. Do not cache a dependency failure as "not found."
- Prefer cache-aside: read from the authoritative store on a miss, then invalidate related entries after a successful write. Order transaction commits and invalidation carefully. A rollback must not leave uncommitted data in the cache. Use a transaction event or another after-commit mechanism when invalidation must follow commit.
- Define how local caches propagate invalidation across instances and how much delay is acceptable. A shared Redis cache does not make database and cache updates atomic. Strict consistency or reliable cross-service invalidation needs a separate design, such as version checks or durable notifications.
- Cache immutable results or independent snapshots so callers cannot mutate shared objects.

## Concurrency, failures, and verification

- Expiration of a hot key can send many requests to the source at once. Use request coalescing, expiration jitter, or controlled refresh when the provider supports it. The scope of `sync` depends on the implementation. Do not assume it provides a distributed lock.
- Define whether requests fall back to the source, degrade, or fail when the cache is unavailable. Limit fallback concurrency to keep a cache failure from overloading the database or downstream services.
- Verify through a Spring bean that the first call reads from the source, later calls hit the cache, and successful writes invalidate or update entries. Cover transaction rollback, tenant isolation, and cache failures when the risk warrants it.
- Use the actual provider to verify TTL, capacity, serialization, and cross-instance behavior. A mock cache cannot prove these semantics.
- Observe hits, misses, evictions, load time, and source load. Use fixed cache names or operation names as metric tags. Do not include cache keys. Compare latency, error rate, and backend load under representative traffic.
