package {packageName}.user;

import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;

interface UserService {
    UserResult create(CreateUserCmd command);
    UserResult get(long id);
    Page<UserResult> search(String q, Boolean enabled, Pageable pageable);
    UserResult update(long id, UpdateUserCmd command);
    void delete(long id);
}

record CreateUserCmd(String email) {}
record UpdateUserCmd(String email, boolean enabled, long version) {}
record UserResult(long id, String email, boolean enabled, long version) {}

class UserNotFoundException extends RuntimeException {}
class StaleUserException extends RuntimeException {}
class NormalizedEmailTooLongException extends RuntimeException {}
