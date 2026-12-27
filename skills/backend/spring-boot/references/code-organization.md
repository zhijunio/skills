# Code organization

Organize packages by business module, not by technical layer. Put classes directly in each module package without nested packages. Use singular package names.

## Naming conventions

| Type | Naming | Example and boundary |
|---|---|---|
| Controller | `*Controller` | `UserController`. Keep the module's HTTP entry point package-private. |
| Service interface | `*Service` | `UserService`. Make it public only when another module needs it. |
| Service implementation | `*ServiceImpl` | `UserServiceImpl`. Keep it package-private for use only within its module. |
| Persistence entity | `*Entity` | `UserEntity`, `AddressEntity`. |
| Repository / Mapper | `*Repository` / `*Mapper` | `UserRepository`, `UserMapper`. |
| Value object | Use a domain noun for `User`. Use `*Record` for other value objects that must be public. | `User`, `UserInfoRecord`. Place each type in its owning module, not in `shared`. |
| Paged response | Spring Data `PagedModel<T>` | Wrap the mapped Spring Data `Page` directly. Do not define a separate pagination metadata type in `shared`. |
| Command | `*Cmd` | `CreateUserCmd`, `UpdateAddressCmd`. Represent business input. Do not use an HTTP request DTO as a substitute. |
| Command result | `*Result` | `LoginResult`, `RegistrationResult`. Represent the result of a use case. |
| DTO | `*Dto` | `UserDto`. Use only when it defines an independent data transfer contract. Avoid duplicating a `*Request` or `*Response`. |
| HTTP request / response | `*Request` / `*Response` | `CreateUserRequest`, `CreateUserResponse`. Define these types only when the API contract needs to evolve independently. |
| Configuration type | `*Config` | `SecurityConfig`. Put global configuration in the root `config` package. |

Keep types package-private by default. Make value objects public when other modules need them. Keep persistence types and module implementations package-private. Do not make a type public only because of its suffix.

## Example package structure

```text
com.example.projectname/
├── ProjectnameApplication.java      # Main Spring Boot application class
├── config/                          # Global configuration
│   ├── WebMvcConfig.java
│   ├── SecurityConfig.java
│   ├── WebSecurityConfig.java
│   └── GlobalExceptionHandler.java
├── shared/                          # Cross-module utilities, such as shared DTOs, base classes, and custom annotations
├── user/
│   ├── User.java                    # Public value object used by other modules
│   ├── UserInfoRecord.java          # Naming example for another public record value object
│   ├── UserRepository.java          # Package-private repository
│   ├── UserService.java             # Public only when another module needs it
│   ├── UserController.java          # Package-private controller
│   └── UserEntity.java              # Package-private persistence entity

└── order/
    ├── OrderRepository.java
    ├── OrderEntity.java
    └── ...
```
