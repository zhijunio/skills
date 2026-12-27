package {packageName}.user;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

class UserEntityTests {
    @Test
    void normalizesTheEmailAndEnablesANewUser() {
        var user = new UserEntity("Example@Example.ORG");
        assertThat(user).extracting("email", "enabled").containsExactly("example@example.org", true);
    }
}
