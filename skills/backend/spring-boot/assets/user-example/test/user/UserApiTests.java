package {packageName}.user;

import static org.springframework.security.test.web.servlet.request.SecurityMockMvcRequestPostProcessors.csrf;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

import org.junit.jupiter.api.Test;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.webmvc.test.autoconfigure.AutoConfigureMockMvc;
import org.springframework.http.MediaType;
import org.springframework.mock.web.MockHttpSession;
import tools.jackson.databind.json.JsonMapper;
import org.springframework.security.test.context.support.WithMockUser;
import org.springframework.test.context.TestConstructor;
import org.springframework.test.web.servlet.MockMvc;

@SpringBootTest(properties = "springdoc.api-docs.enabled=false")
@AutoConfigureMockMvc
@TestConstructor(autowireMode = TestConstructor.AutowireMode.ALL)
class UserApiTests {
    private static final String USERS = "/api/users";
    private final MockMvc mvc;

    private final JsonMapper mapper;

    UserApiTests(MockMvc mvc, JsonMapper mapper) {
        this.mapper = mapper;
        this.mvc = mvc;
    }

    private String create(String email) throws Exception {
        return mvc.perform(post(USERS).with(csrf()).contentType(MediaType.APPLICATION_JSON)
                        .content("{\"email\":\"" + email + "\"}"))
                .andExpect(status().isCreated())
                .andExpect(jsonPath("$.version").value(0))
                .andReturn().getResponse().getHeader("Location");
    }

    @Test
    @WithMockUser(roles = "ADMIN")
    void disabledContractIsNotPublished() throws Exception {
        mvc.perform(get("/v3/api-docs")).andExpect(status().isNotFound());
    }

    @Test
    @WithMockUser(roles = "ADMIN")
    void submitsTheIssuedCsrfTokenWithItsSession() throws Exception {
        var result = mvc.perform(get("/api/csrf")).andExpect(status().isOk()).andReturn();
        var session = (MockHttpSession) result.getRequest().getSession(false);
        var csrf = mapper.readTree(result.getResponse().getContentAsByteArray());
        mvc.perform(post(USERS).session(session)
                        .header(csrf.get("headerName").asString(), csrf.get("token").asString())
                        .contentType(MediaType.APPLICATION_JSON).content("{\"email\":\"session@example.org\"}"))
                .andExpect(status().isCreated());
    }

    @Test
    @WithMockUser(roles = "READER")
    void rejectsOffsetsOutsideTheJpaRange() throws Exception {
        mvc.perform(get(USERS).param("page", "2147483647").param("size", "2"))
                .andExpect(status().isBadRequest());
    }

    @Test
    @WithMockUser(roles = "READER")
    void rejectsRepeatedSearchParameters() throws Exception {
        rejectRepeated("q", "first", "second");
        rejectRepeated("enabled", "true", "false");
        rejectRepeated("page", "0", "-1");
        rejectRepeated("size", "1", "101");
        rejectRepeated("sort", "email", "asc");
        mvc.perform(get(USERS).param("size", "1").param("size[]", "101")).andExpect(status().isBadRequest());
        mvc.perform(get(USERS).param("sort[]", "email", "asc")).andExpect(status().isBadRequest());
    }

    private void rejectRepeated(String name, String first, String second) throws Exception {
        mvc.perform(get(USERS).param(name, first, second))
                .andExpect(status().isBadRequest())
                .andExpect(content().contentTypeCompatibleWith(MediaType.APPLICATION_PROBLEM_JSON))
                .andExpect(jsonPath("$.status").value(400));
    }

    @Test
    @WithMockUser(roles = "READER")
    void requiresDecimalPagination() throws Exception {
        mvc.perform(get(USERS).param("page", "0x10")).andExpect(status().isBadRequest());
        mvc.perform(get(USERS).param("size", "1 0")).andExpect(status().isBadRequest());
        mvc.perform(get(USERS).param("page", "0").param("size", "100")).andExpect(status().isOk());
        mvc.perform(get(USERS).param("size[]", "7"))
                .andExpect(status().isOk()).andExpect(jsonPath("$.page.size").value(7));
        for (var query : new String[]{"?page&size", "?page=&size="}) {
            mvc.perform(get(USERS + query)).andExpect(status().isOk())
                    .andExpect(jsonPath("$.page.number").value(0))
                    .andExpect(jsonPath("$.page.size").value(20));
        }
    }

    @Test
    @WithMockUser(roles = "READER")
    void rejectsNulInSearchText() throws Exception {
        mvc.perform(get(USERS).param("q", "a\0b"))
                .andExpect(status().isBadRequest())
                .andExpect(content().contentTypeCompatibleWith(MediaType.APPLICATION_PROBLEM_JSON))
                .andExpect(jsonPath("$.status").value(400));
    }

    @Test
    void probesRemainPublic() throws Exception {
        mvc.perform(get("/actuator/health/liveness")).andExpect(status().isOk());
        mvc.perform(get("/actuator/health/readiness")).andExpect(status().isOk());
        mvc.perform(get(USERS)).andExpect(status().isUnauthorized());
        mvc.perform(get("/api/csrf")).andExpect(status().isUnauthorized());
    }

    @Test
    @WithMockUser(roles = "READER")
    void readerCannotWrite() throws Exception {
        mvc.perform(get(USERS)).andExpect(status().isOk());
        mvc.perform(post(USERS).with(csrf()).contentType(MediaType.APPLICATION_JSON)
                .content("{\"email\":\"reader@example.org\"}")).andExpect(status().isForbidden());
    }

    @Test
    @WithMockUser(roles = "ADMIN")
    void changesAreCommittedAndStaleRequestsCannotOverwriteThem() throws Exception {
        var path = create("edit@example.org");
        var change = "{\"email\":\"new@example.org\",\"enabled\":false,\"version\":0}";
        mvc.perform(put(path).with(csrf()).contentType(MediaType.APPLICATION_JSON).content(change))
                .andExpect(status().isOk()).andExpect(jsonPath("$.version").value(1));
        mvc.perform(put(path).with(csrf()).contentType(MediaType.APPLICATION_JSON)
                .content(change.replace("new@", "stale@"))).andExpect(status().isConflict());
        mvc.perform(get(path)).andExpect(jsonPath("$.email").value("new@example.org"));
        mvc.perform(delete(path).with(csrf())).andExpect(status().isNoContent());
        mvc.perform(get(path)).andExpect(status().isNotFound()).andExpect(jsonPath("$.status").value(404));
    }

    @Test
    @WithMockUser(roles = "ADMIN")
    void rejectsCoercedUpdateFieldsWithoutWriting() throws Exception {
        var path = create("typed@example.org");
        for (var fields : new String[]{
                "\"enabled\":false,\"version\":0.9",
                "\"enabled\":false,\"version\":-0.5",
                "\"enabled\":false,\"version\":\"0\"",
                "\"enabled\":\"false\",\"version\":0",
                "\"enabled\":2,\"version\":0"}) {
            var body = "{\"email\":\"changed@example.org\"," + fields + "}";
            mvc.perform(put(path).with(csrf()).contentType(MediaType.APPLICATION_JSON).content(body))
                    .andExpect(status().isBadRequest())
                    .andExpect(content().contentTypeCompatibleWith(MediaType.APPLICATION_PROBLEM_JSON))
                    .andExpect(jsonPath("$.status").value(400));
        }
        mvc.perform(get(path)).andExpect(status().isOk())
                .andExpect(jsonPath("$.email").value("typed@example.org"))
                .andExpect(jsonPath("$.enabled").value(true)).andExpect(jsonPath("$.version").value(0));
    }

    @Test
    @WithMockUser(roles = "ADMIN")
    void enforcesTheEmailLimitAfterNormalization() throws Exception {
        var domain = "@" + ("x".repeat(60) + ".").repeat(3) + "org";
        var original = "a".repeat(64) + domain + "net";
        var path = create(original);
        var longLocalPart = "İ".repeat(33) + "@example.org";
        var longAddress = "İ" + "a".repeat(62) + domain + "nets";
        for (String expanded : new String[]{longLocalPart, longAddress}) {
            mvc.perform(post(USERS).with(csrf()).contentType(MediaType.APPLICATION_JSON)
                            .content("{\"email\":\"" + expanded + "\"}"))
                    .andExpect(status().isBadRequest()).andExpect(jsonPath("$.status").value(400));
            mvc.perform(put(path).with(csrf()).contentType(MediaType.APPLICATION_JSON)
                            .content("{\"email\":\"" + expanded + "\",\"enabled\":false,\"version\":0}"))
                    .andExpect(status().isBadRequest()).andExpect(jsonPath("$.status").value(400));
        }
        mvc.perform(get(path)).andExpect(status().isOk()).andExpect(jsonPath("$.email").value(original))
                .andExpect(jsonPath("$.enabled").value(true)).andExpect(jsonPath("$.version").value(0));
    }

    @Test
    @WithMockUser(roles = "ADMIN")
    void rejectsInvalidWrites() throws Exception {
        mvc.perform(post(USERS)).andExpect(status().isForbidden());
        mvc.perform(post(USERS).with(csrf()).contentType(MediaType.APPLICATION_JSON)
                .content("{\"email\":\"invalid\"}")).andExpect(status().isBadRequest());
        create("unique@example.org");
        mvc.perform(post(USERS).with(csrf()).contentType(MediaType.APPLICATION_JSON)
                        .content("{\"email\":\"UNIQUE@example.org\"}"))
                .andExpect(status().isConflict()).andExpect(jsonPath("$.detail").value("Email already registered"));
    }

    @Test
    @WithMockUser(roles = "ADMIN")
    void findsUsersByTheirOriginalEmail() throws Exception {
        var email = "İpek@Example.org";
        create(email);
        mvc.perform(get(USERS).param("q", email)).andExpect(status().isOk())
                .andExpect(jsonPath("$.content[0].email").value("i\u0307pek@example.org"));
        mvc.perform(get(USERS).param("q", "İpek").param("enabled", "true"))
                .andExpect(status().isOk()).andExpect(jsonPath("$.page.totalElements").value(1));
    }

    @Test
    @WithMockUser(roles = "ADMIN")
    void paginatesFilteredResultsWithStableTies() throws Exception {
        create("tie-b@example.org");
        create("tie-a@example.org");
        mvc.perform(get(USERS).param("q", "tie-").param("enabled", "true")
                        .param("sort", "enabled,desc").param("size", "1").param("page", "1"))
                .andExpect(status().isOk()).andExpect(jsonPath("$.page.totalElements").value(2))
                .andExpect(jsonPath("$.content[0].email").value("tie-a@example.org"));
        mvc.perform(get(USERS).param("sort", "email,asc").param("q", "tie-"))
                .andExpect(jsonPath("$.content[0].email").value("tie-a@example.org"));
        mvc.perform(get(USERS).param("sort", "version,desc")).andExpect(status().isBadRequest());
        mvc.perform(get(USERS).param("size", "101")).andExpect(status().isBadRequest());
    }
}
