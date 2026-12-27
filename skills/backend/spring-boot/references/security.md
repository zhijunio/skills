# Spring Security

Configure Spring Security for the application's authentication model, public endpoints, and data boundaries. Check the resolved Spring Boot and Spring Security versions, existing filter chains, and identity provider contract first. Do not treat example configuration as a default to copy. Do not add an authorization server, JWT issuance, MFA, or security infrastructure without a requirement.

## Choose an authentication model

| Need | Spring Security feature | Boundary |
|---|---|---|
| Browser app with server-side login | `formLogin` and a secure session | Keep CSRF protection when browsers send session cookies automatically. Set cookie security attributes, session expiry, and logout behavior. |
| API that accepts OAuth2 Bearer access tokens | OAuth2 Resource Server | Validates tokens and establishes the authenticated principal. It does not issue tokens. Validate signatures or opaque tokens, issuer, audience, expiry, and authorization claims. |
| User login through an external identity provider | OAuth2 Client `oauth2Login` | Validate the OIDC identity. Bind local accounts to a trusted issuer and subject. Do not use a changeable email address as the sole identity key. |
| Service calls an external API on behalf of a user | OAuth2 Client | Define outbound authorization and credential forwarding separately. Do not use an outbound OAuth2 Client as inbound API authentication. |
| Services authenticate each other with certificates | mTLS and application authorization | A TLS client certificate establishes a transport identity. Define how certificates map to application principals, permissions, and rotation. |

If the application issues tokens, define the issuer, audience, algorithm and key rotation, access and refresh token lifetimes, revocation, and replay protection. Prefer an established identity provider and a Resource Server unless the application must act as an authorization server.

## SecurityFilterChain and routes

- Default to denying access. List anonymous endpoints explicitly, then require authentication for other requests. Define public access by HTTP method and path. Avoid broad patterns that can expose write operations accidentally.
- Use multiple `SecurityFilterChain` beans only for request sets that need different security policies. Restrict each chain with `securityMatcher`, check their order, and provide a fallback chain for unmatched requests.
- Do not use `web.ignoring()` to bypass the entire security filter chain for ordinary static assets or public endpoints. Prefer `permitAll()` for anonymous access so security headers and other filters still apply.
- Configure login, OAuth callbacks, error pages, static assets, and Actuator probes for the deployment. If a security filter chain is enabled, allow required `/actuator/health/**` probes and verify that liveness and readiness requests are reachable.
- Configure CORS only for actual UI origins and required methods and headers. Specify exact origins when credentials are allowed. Do not use `*`. CORS is not authentication or authorization.

This configuration uses the same routes as the [User API example](web.md#spring-mvc). Creating a user requires a Bearer token with the `user.write` scope. Reading users and enabled OpenAPI or Swagger UI routes require authentication. Health probes allow anonymous access. Undeclared routes are denied by default. Disable CSRF only after confirming that browsers do not send the credentials automatically.

```java
@Configuration
class ApiSecurityConfig {
	@Bean
	SecurityFilterChain apiSecurityFilterChain(HttpSecurity http) {
		return http
			.csrf(AbstractHttpConfigurer::disable)
			.sessionManagement(session -> session
				.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
			.authorizeHttpRequests(authorize -> authorize
				.requestMatchers("/actuator/health/**").permitAll()
				.requestMatchers("/v3/api-docs/**", "/swagger-ui/**", "/swagger-ui.html").authenticated()
				.requestMatchers(HttpMethod.POST, "/api/users").hasAuthority("SCOPE_user.write")
				.requestMatchers(HttpMethod.GET, "/api/users/**").authenticated()
				.anyRequest().denyAll())
			.oauth2ResourceServer(resourceServer -> resourceServer
				.jwt(Customizer.withDefaults()))
			.build();
	}
}
```

The example omits imports and issuer configuration. Keep CSRF protection for session login and APIs whose cookies browsers send automatically. Verify the real request flow with the [authentication tests](testing.md#authentication-and-authorization). Test a create request without `user.write`, an authorized create, an unauthenticated read, an authenticated read, and an undeclared route.

## Authentication and sessions

- Prefer the authentication flows and protocol support provided by Spring Security. Do not parse passwords or Bearer tokens by hand or implement a custom token validation filter.
- Store and verify passwords with `PasswordEncoder`. Prefer an adaptive one-way hash. Tune its strength for deployment hardware and login throughput. Use a compatible migration strategy, such as `DelegatingPasswordEncoder`, when changing the encoding policy.
- Enable session fixation protection for session login. Set idle and absolute timeouts for the business risk. Update or invalidate sessions correctly on login, permission changes, and logout.
- Apply rate limits and abuse protection to login, public registration, password reset, MFA, and token exchange endpoints. Responses for ordinary callers must not reveal whether an account exists or credentials are correct. Return account conflict details only to callers with the required user management permission.
- Do not log passwords, full access or refresh tokens, cookies, session IDs, private keys, or MFA codes. Audit only the principal, time, outcome, and correlation data needed for successful and failed authentication.

## CSRF, tokens, and browser boundaries

- Credentials that browsers send automatically, such as session cookies, may be vulnerable to CSRF. Keep CSRF protection. Configure token delivery and secure cookie attributes for the frontend architecture.
- Whether to disable CSRF for a Bearer-only API depends on whether browsers send the token automatically and how the token is stored. Confirm actual client behavior and credential boundaries before configuring and verifying it.
- Do not put access tokens in URLs, logs, or unprotected persistent storage. Validate token type, signature or introspection result, issuer, audience, expiry, and required permission claims.
- XSS, CORS, and CSRF protect different boundaries. Restrict trusted origins, encode output correctly, and keep applicable browser protections. Do not weaken CORS as a substitute for authorization.

## Authorization and identity mapping

- Derive permissions from verified identities and trusted claims. Map external roles or scopes to explicit application permissions. Reject unknown or malformed permission data.
- Use route authorization for coarse-grained access and method or service authorization for business operations. Restrict reads and writes by the current principal, tenant, and resource ownership. Do not grant access based only on a client-supplied resource ID.
- Apply the same resource boundaries to lists, details, bulk operations, exports, background tasks, and indirect calls. Give system tasks and background consumers explicit service identities with least privilege.
- Use method security annotations such as `@PreAuthorize` only when the service proxy boundary is clear. After enabling method security, verify the proxy call path. Calls within the same class do not pass through a Spring proxy.
- Distinguish unauthenticated callers from authenticated callers without permission. Follow the API error contract. Do not reveal whether a resource exists unless the business requires it.

## OAuth2 and OIDC configuration

- Provide client IDs, secrets, issuer, and endpoints through controlled configuration. Inject production secrets through the environment or a secrets manager. Do not put them in source code, images, real example configuration, or logs.
- Use the verified OIDC `iss` and `sub` claims as the stable external identity key. Complete account merges or email links through an explicit, verified flow.
- Configure the Resource Server to validate the expected audience and issuer. Do not accept a token only because its signature is valid. Define role or scope claim names, formats, and prefixes explicitly when mapping authorization.
- Let the responsible system handle token issuance, refresh, revocation, and key management. A Resource Server must not extend token lifetimes or accept tokens issued for another service or purpose.

## Multi-factor authentication

- Implement MFA only when required. Check which mechanisms the resolved Spring Security version and identity provider support. Then choose framework factor authentication or a supported external option.
- Bind each challenge to a principal and operation. Set an expiry, single-use behavior, and attempt limit. Do not grant the related permission until factor verification succeeds. Resetting or replacing a factor requires a separate account recovery flow.
- Reauthenticate or require another factor for high-risk operations according to risk. Do not assume that an existing login meets a higher assurance level.

## SSL Bundles and certificate reload

Spring Boot 4 uses named SSL Bundles to manage TLS material for server or client connections. If the User API application terminates TLS, use this configuration to enable HTTPS on the embedded server:

```yaml
spring:
  ssl:
    bundle:
      pem:
        web-server:
          keystore:
            certificate: file:/etc/tls/tls.crt
            private-key: file:/etc/tls/tls.key
          reload-on-update: true

server:
  port: 8443
  ssl:
    bundle: web-server
```

- `reload-on-update` applies to file-based PEM Bundles. Spring Boot watches key material files and reloads the Bundle. Only consumers that support reloadable Bundles, including Tomcat and the Netty web server, update active TLS configuration. Check support and reload behavior for other servers and client libraries.
- SSL Bundles can use JKS or PKCS12, but the PEM file watcher configuration above does not reload them. Whether a certificate update takes effect depends on consumer support for reload.
- Spring Boot watches and loads certificates. It does not issue or renew them. External systems such as cert-manager or Certbot handle renewal. The application reads files mounted securely by the deployment platform.
- Ensure the process can read certificate files and deployment updates trigger file watching. Verify the new certificate, full chain, private key match, and client trust. Hot reload does not replace key protection or update TLS sessions on existing connections.
- If a proxy or gateway terminates TLS, configure transport protection from the proxy to the application and define the proxy trust boundary separately. Trust forwarded headers only from trusted proxies. Block external clients from forging them.

## Configuration and verification checklist

- After configuring security, check every `SecurityFilterChain` matcher, order, and fallback behavior. Give each new endpoint an explicit anonymous or authorization policy.
- Cover observable behavior for anonymous access, valid identities, invalid or expired credentials, insufficient permissions, resource ownership, tenant isolation, CSRF when applicable, CORS, and health probes.
- Check that error responses and logs contain no credentials or sensitive identity data. Confirm production has no debug mode, development secrets, or broad anonymous rules.
- Verify properties, APIs, and consumer compatibility against the resolved Spring Boot and Spring Security versions. Do not infer current behavior from examples for another major version.
