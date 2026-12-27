package {packageName}.config;

import io.swagger.v3.oas.annotations.enums.SecuritySchemeType;
import io.swagger.v3.oas.annotations.security.SecurityScheme;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.http.HttpMethod;
import org.springframework.http.HttpStatus;
import org.springframework.security.config.Customizer;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.core.userdetails.User;
import org.springframework.security.core.userdetails.UserDetailsService;
import org.springframework.security.provisioning.InMemoryUserDetailsManager;
import org.springframework.security.web.SecurityFilterChain;

@Configuration
@SecurityScheme(name = "basicAuth", type = SecuritySchemeType.HTTP, scheme = "basic")
class ApiSecurityConfig {
    @Bean
    UserDetailsService accounts(@Value("${DEMO_ADMIN_PASSWORD_HASH:}") String hash) {
        var accounts = new InMemoryUserDetailsManager();
        if (hash.startsWith("{bcrypt}")) {
            accounts.createUser(User.withUsername("admin").password(hash).roles("ADMIN").build());
        }
        return accounts;
    }

    @Bean
    SecurityFilterChain api(HttpSecurity http) {
        return http.httpBasic(Customizer.withDefaults())
                .exceptionHandling(errors -> errors.accessDeniedHandler((request, response, denied) ->
                        response.setStatus(HttpStatus.FORBIDDEN.value())))
                .authorizeHttpRequests(routes -> routes
                        .requestMatchers("/actuator/health/**").permitAll()
                        .requestMatchers(HttpMethod.GET, "/api/csrf", "/v3/api-docs").hasRole("ADMIN")
                        .requestMatchers(HttpMethod.GET, "/api/users/**").hasAnyRole("READER", "ADMIN")
                        .requestMatchers("/api/users/**").hasRole("ADMIN")
                        .anyRequest().denyAll())
                .build();
    }
}
