# API contracts for user interfaces

Use this reference when a browser UI or generated client consumes the API. Describe stable business capabilities, not temporary page layouts. Add only fields that clients need and whose meaning is stable.

## REST API conventions

- Use lowercase, hyphenated plural names for resource collections. Use HTTP methods for reads, creates, replacements, partial updates, and deletes. Do not put actions in paths. Keep relationship paths to three levels or fewer and use no more than two `{id}` placeholders per path. Keep Java package and business module names singular.
- Return `200` for successful reads and updates. Return `201` and a resource location for creates. Return `204` for deletes without a response body. Use `400`, `401`, `403`, `404`, `409`, and `429` for invalid input, unauthenticated requests, forbidden requests, missing resources, state conflicts, and rate limits. See [Errors and security](#errors-and-security) for field errors.
- Define the rate-limit subject, quota, and time window. Return `429` and a retry time according to the contract. Use shared state or a gateway policy across instances so separate counters do not change the total quota.
- Keep request, response, and error structures consistent within an API. Preserve published contracts. Evolve incompatible changes according to the [API versioning rules](web.md#api-versioning).

### Lists and filters

- Keep existing parameters. Use `q`, `page`, `size`, and `sort` for new collection APIs. Pages start at 0. Default to 20 items per page and enforce a maximum size. Allowlist public sort fields and directions. Add a stable secondary sort to break ties.
- Preserve published pagination envelopes. For new paginated collections return Spring Data `PagedModel<T>`. Its JSON includes `content` and `page.number`, `page.size`, `page.totalElements`, and `page.totalPages`. Do not expose Spring Data `Page` or `Slice` in the public schema.
- Document filters, allowed values, defaults, and the behavior for empty, invalid, and combined filters in OpenAPI. Keep parameter names and paging semantics stable for existing clients. Evolve incompatible changes through a versioned contract.

### Errors and security

- Use RFC 9457 Problem Details for errors in new APIs. Add a stable `errors: [{field, code, message}]` extension when clients need field-level feedback.
- Document expected status codes and error schemas for every OpenAPI operation. Responses must not expose stack traces, internal exception messages, secrets, or implementation details.
- Document the authentication scheme and required permissions. Do not put client secrets in the UI. Authorize every operation and resource on the server, and list anonymous endpoints explicitly.

## Verify the generated contract

Use the project's OpenAPI endpoint in a test profile with its actual security chain. Compare each changed operation to a real request. After creation follow the returned Location and compare the retrieved resource with the response. Test the deployed context path and exclude creation-only query parameters. For collections follow schema references through the item and pagination metadata, and for rejected writes compare the error media type and stable fields. Check authenticated success separately from anonymous and forbidden requests. Verify that authentication failures do not claim a successful response body. Keep the deployed documentation policy unchanged. See the [local example](user-example.md#contract-and-concurrency-tests).

## Compare published versions

For an existing client, compare the last published spec with the candidate generated under equivalent settings. Prefer the project's compatibility tooling. For two self-contained local files, the example below uses [oasdiff](https://github.com/oasdiff/oasdiff/releases/tag/v1.46.0) from the skill directory.

```sh
oasdiff breaking --allow-external-refs=false --fail-on ERR \
  --severity-levels assets/oasdiff-levels.txt \
  /path/to/published.json /path/to/candidate.json
```

The [strict example policy](../assets/oasdiff-levels.txt) treats removal of optional response properties as an error because clients may consume those fields. Use the project's documented policy when it differs. Review warnings too. An unreadable document, unresolved reference or tool failure leaves compatibility unverified.

For a breaking change, preserve the old behavior or agree on a migration path with consumers. Also replay requests for pagination origin, stable ordering, default values, authorization and error fields. An unchanged schema alone cannot establish these behaviors.
