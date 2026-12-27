package {packageName}.user;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.Parameter;
import io.swagger.v3.oas.annotations.headers.Header;
import io.swagger.v3.oas.annotations.media.Content;
import io.swagger.v3.oas.annotations.media.Schema;
import io.swagger.v3.oas.annotations.responses.ApiResponse;
import io.swagger.v3.oas.annotations.security.SecurityRequirement;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.validation.Valid;
import jakarta.validation.constraints.*;
import java.net.URI;
import java.util.Set;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Sort;
import org.springframework.data.web.PagedModel;
import org.springframework.http.HttpStatus;
import org.springframework.http.ProblemDetail;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;

@RestController
@SecurityRequirement(name = "basicAuth")
@ApiResponse(responseCode = "401", description = "Authentication required", content = @Content)
@ApiResponse(responseCode = "403", description = "Missing role or invalid CSRF token", content = @Content)
@RequestMapping("/api/users")
class UserController {
    private final UserService users;

    UserController(UserService users) {
        this.users = users;
    }

    record CreateRequest(@NotBlank @Email @Size(min = 1, max = 254) String email) {}
    record UpdateRequest(@NotBlank @Email @Size(min = 1, max = 254) String email,
                         @NotNull Boolean enabled, @NotNull @PositiveOrZero Long version) {}

    @Operation(summary = "Create a user", description = "ADMIN. Obtain a token from GET /api/csrf and reuse its session and header.")
    @ApiResponse(responseCode = "201", description = "Created", useReturnTypeSchema = true,
            headers = @Header(name = "Location", description = "Created user URI", schema = @Schema(type = "string")))
    @ApiResponse(responseCode = "400", description = "Invalid input",
            content = @Content(mediaType = "application/problem+json", schema = @Schema(implementation = ProblemDetail.class)))
    @ApiResponse(responseCode = "409", description = "Duplicate email",
            content = @Content(mediaType = "application/problem+json", schema = @Schema(implementation = ProblemDetail.class)))
    @PostMapping
    ResponseEntity<UserResult> create(@Valid @RequestBody CreateRequest body, HttpServletRequest request) {
        var user = users.create(new CreateUserCmd(body.email()));
        return ResponseEntity.created(URI.create(request.getRequestURI() + "/" + user.id())).body(user);
    }

    @Operation(summary = "Retrieve a user", description = "READER or ADMIN.")
    @ApiResponse(responseCode = "200", description = "OK", useReturnTypeSchema = true)
    @ApiResponse(responseCode = "400", description = "Invalid input",
            content = @Content(mediaType = "application/problem+json", schema = @Schema(implementation = ProblemDetail.class)))
    @ApiResponse(responseCode = "404", description = "User not found",
            content = @Content(mediaType = "application/problem+json", schema = @Schema(implementation = ProblemDetail.class)))
    @GetMapping("/{id}")
    UserResult get(@PathVariable long id) {
        return users.get(id);
    }

    @Operation(summary = "Search users", description = "READER or ADMIN. Supply each query parameter at most once. "
            + "Use decimal digits for page and size. Search text cannot contain NUL.")
    @ApiResponse(responseCode = "200", description = "OK", useReturnTypeSchema = true)
    @ApiResponse(responseCode = "400", description = "Invalid input",
            content = @Content(mediaType = "application/problem+json", schema = @Schema(implementation = ProblemDetail.class)))
    @GetMapping
    PagedModel<UserResult> search(HttpServletRequest request,
                                  @RequestParam(defaultValue = "") @Size(max = 254) @Pattern(regexp = "^[^\\x00]*$") String q,
                                  @RequestParam(required = false) Boolean enabled,
                                  @RequestParam(defaultValue = "0") @Min(0) int page,
                                  @RequestParam(defaultValue = "20") @Min(1) @Max(100) int size,
                                  @Parameter(description = "One field and direction. Equal values use ascending ID.",
                                          schema = @Schema(defaultValue = "id,asc", allowableValues = {"id,asc", "id,desc", "email,asc",
                                                  "email,desc", "enabled,asc", "enabled,desc"}))
                                  @RequestParam(defaultValue = "id,asc") String sort) {
        validateSearchParameters(request);
        if ((long) page * size > Integer.MAX_VALUE) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Page offset is too large");
        }
        var parts = sort.split(",", -1);
        if (parts.length != 2 || !Set.of("id", "email", "enabled").contains(parts[0])
                || !Set.of("asc", "desc").contains(parts[1])) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Unsupported sort");
        }
        var order = Sort.by(Sort.Direction.fromString(parts[1]), parts[0]);
        if (!parts[0].equals("id")) order = order.and(Sort.by("id"));
        return new PagedModel<>(users.search(q, enabled, PageRequest.of(page, size, order)));
    }

    private static void validateSearchParameters(HttpServletRequest request) {
        for (var name : Set.of("q", "enabled", "page", "size", "sort")) {
            var direct = request.getParameterValues(name);
            var bracketed = request.getParameterValues(name + "[]");
            var values = direct != null ? direct : bracketed;
            if (values == null) continue;
            if (values.length != 1 || (direct != null && bracketed != null)) {
                throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Repeated parameter " + name);
            }
            var value = values[0];
            if (value != null && (name.equals("page") || name.equals("size")) && !value.matches("[0-9]*")) {
                throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Expected decimal digits for " + name);
            }
        }
    }

    @Operation(summary = "Update a user at the submitted version", description = "ADMIN. Obtain a token from GET /api/csrf and reuse its session and header.")
    @ApiResponse(responseCode = "200", description = "OK", useReturnTypeSchema = true)
    @ApiResponse(responseCode = "400", description = "Invalid input",
            content = @Content(mediaType = "application/problem+json", schema = @Schema(implementation = ProblemDetail.class)))
    @ApiResponse(responseCode = "404", description = "User not found",
            content = @Content(mediaType = "application/problem+json", schema = @Schema(implementation = ProblemDetail.class)))
    @ApiResponse(responseCode = "409", description = "Duplicate email or concurrent update",
            content = @Content(mediaType = "application/problem+json", schema = @Schema(implementation = ProblemDetail.class)))
    @PutMapping("/{id}")
    UserResult update(@PathVariable long id, @Valid @RequestBody UpdateRequest body) {
        return users.update(id, new UpdateUserCmd(body.email(), body.enabled(), body.version()));
    }

    @Operation(summary = "Delete a user", description = "ADMIN. Obtain a token from GET /api/csrf and reuse its session and header.")
    @ApiResponse(responseCode = "204", description = "Deleted", content = @Content)
    @ApiResponse(responseCode = "400", description = "Invalid input",
            content = @Content(mediaType = "application/problem+json", schema = @Schema(implementation = ProblemDetail.class)))
    @ApiResponse(responseCode = "404", description = "User not found",
            content = @Content(mediaType = "application/problem+json", schema = @Schema(implementation = ProblemDetail.class)))
    @ApiResponse(responseCode = "409", description = "Concurrent update",
            content = @Content(mediaType = "application/problem+json", schema = @Schema(implementation = ProblemDetail.class)))
    @DeleteMapping("/{id}")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    void delete(@PathVariable long id) {
        users.delete(id);
    }
}
