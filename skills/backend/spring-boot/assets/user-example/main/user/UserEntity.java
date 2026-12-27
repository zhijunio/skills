package {packageName}.user;

import jakarta.persistence.*;
import java.util.Locale;

@Entity
@Table(name = "app_user")
class UserEntity {
    private static final int EMAIL_LIMIT = 254;
    private static final int LOCAL_PART_LIMIT = 64;

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, length = EMAIL_LIMIT)
    private String email;

    @Column(nullable = false)
    private boolean enabled;

    @Version
    private Long version;

    protected UserEntity() {}

    UserEntity(String email) {
        this.email = normalize(email);
        this.enabled = true;
    }

    void update(UpdateUserCmd command) {
        if (version != command.version()) throw new StaleUserException();
        email = normalize(command.email());
        enabled = command.enabled();
    }

    private static String normalize(String email) {
        var normalized = email.toLowerCase(Locale.ROOT);
        if (normalized.length() > EMAIL_LIMIT || normalized.lastIndexOf('@') > LOCAL_PART_LIMIT) {
            throw new NormalizedEmailTooLongException();
        }
        return normalized;
    }

    UserResult result() {
        return new UserResult(id, email, enabled, version);
    }
}
