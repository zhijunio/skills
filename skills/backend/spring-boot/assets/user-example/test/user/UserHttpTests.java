package {packageName}.user;

import static org.assertj.core.api.Assertions.assertThat;

import jakarta.servlet.ServletContext;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.time.Duration;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.test.context.TestConstructor;

@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
@TestConstructor(autowireMode = TestConstructor.AutowireMode.ALL)
class UserHttpTests {
    private final URI users;

    UserHttpTests(@Value("${local.server.port}") int port, ServletContext context) {
        users = URI.create("http://127.0.0.1:" + port + context.getContextPath() + "/api/users");
    }

    @Test
    void distinguishesAuthenticationFromMissingCsrfOverHttp() throws Exception {
        var read = HttpRequest.newBuilder(users).timeout(Duration.ofSeconds(10)).GET().build();
        var write = HttpRequest.newBuilder(users).timeout(Duration.ofSeconds(10))
                .header("Content-Type", "application/json")
                .POST(HttpRequest.BodyPublishers.ofString("{}")).build();
        try (var client = HttpClient.newHttpClient()) {
            var challenge = client.send(read, HttpResponse.BodyHandlers.discarding());
            assertThat(challenge.statusCode()).isEqualTo(401);
            assertThat(challenge.headers().firstValue("WWW-Authenticate")).isPresent();
            var denied = client.send(write, HttpResponse.BodyHandlers.discarding());
            assertThat(denied.statusCode()).isEqualTo(403);
            assertThat(denied.headers().firstValue("WWW-Authenticate")).isEmpty();
        }
    }
}
