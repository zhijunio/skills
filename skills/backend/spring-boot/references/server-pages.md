# Server-rendered pages with Spring MVC

Use the template engine and frontend dependencies already selected by the project. For a new project, choose one template engine and check its Spring Boot integration. Thymeleaf is supported by Boot's built-in auto-configuration. For JTE, use a starter that matches the Boot major version. Thymeleaf can work with htmx and Shadleaf. Shadleaf is a component dialect and Spring Boot starter, not a template engine. It requires Spring Boot 4.1 or later. Check its compatibility table and static asset build process before adoption. Use htmx with a template when the server should return HTML fragments to update part of a page. Handle a standalone SPA with the project's existing frontend setup and skills.

## Thymeleaf

- Keep presentation in templates. Keep business rules and authorization on the server. Prefer existing Thymeleaf fragments. Choose layout and security dialects only when the project needs them. Check the resolved versions for Spring Security compatibility.
- Show field errors when form validation fails. Redirect after a successful submission according to the existing flow. Expose only the fields needed by the page. Test the view, model, validation, redirects, and key access rules.

## JTE

- Use a JTE integration that matches the project's Spring Boot major version. Precompile templates through the build or enable development-time compilation as required by the deployment. Pass explicit model types to templates. Keep presentation and formatting in templates, and keep business decisions and authorization on the server.
- Verify that template compilation runs in the Wrapper and CI builds, runtime views resolve, and production packaging does not depend on development file watching or a JDK compiler. Test views, models, form errors, and key access rules.

## htmx

- Route htmx requests through Spring MVC and the same backend use cases. Return an explicit HTML fragment for a partial update. Return a full page or redirect according to project conventions for full navigation. Do not infer undefined business semantics from request headers alone.
- For session or cookie authentication, follow the project's CSRF configuration for write requests. Confirm that htmx sends the required token. Do not weaken authorization or CSRF to simplify partial updates.
- Verify response shapes, status codes, validation errors, and redirects for both normal browser and htmx requests. Cover target updates, empty results, and failures. Add real browser checks when an interaction depends on browser events or client scripts.
