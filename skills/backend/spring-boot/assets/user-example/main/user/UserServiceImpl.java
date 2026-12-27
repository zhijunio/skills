package {packageName}.user;

import java.util.Locale;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
@Transactional(readOnly = true)
class UserServiceImpl implements UserService {
    private final UserRepository users;

    UserServiceImpl(UserRepository users) {
        this.users = users;
    }

    @Override
    @Transactional(rollbackFor = Exception.class)
    public UserResult create(CreateUserCmd command) {
        return users.saveAndFlush(new UserEntity(command.email())).result();
    }

    @Override
    public UserResult get(long id) {
        return requireUser(id).result();
    }

    @Override
    public Page<UserResult> search(String q, Boolean enabled, Pageable pageable) {
        var term = q.toLowerCase(Locale.ROOT);
        var page = enabled == null
                ? users.findByEmailContainingIgnoreCase(term, pageable)
                : users.findByEmailContainingIgnoreCaseAndEnabled(term, enabled, pageable);
        return page.map(UserEntity::result);
    }

    @Override
    @Transactional(rollbackFor = Exception.class)
    public UserResult update(long id, UpdateUserCmd command) {
        var user = requireUser(id);
        user.update(command);
        users.flush();
        return user.result();
    }

    @Override
    @Transactional(rollbackFor = Exception.class)
    public void delete(long id) {
        users.delete(requireUser(id));
    }

    private UserEntity requireUser(long id) {
        return users.findById(id).orElseThrow(UserNotFoundException::new);
    }
}
