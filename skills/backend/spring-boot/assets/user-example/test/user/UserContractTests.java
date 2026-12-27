package {packageName}.user;

import static org.assertj.core.api.Assertions.assertThat;
import static org.springframework.security.test.web.servlet.request.SecurityMockMvcRequestPostProcessors.csrf;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

import java.math.BigDecimal;
import org.junit.jupiter.api.Test;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.webmvc.test.autoconfigure.AutoConfigureMockMvc;
import org.springframework.core.env.Environment;
import org.springframework.http.MediaType;
import org.springframework.security.test.context.support.WithMockUser;
import org.springframework.test.context.TestConstructor;
import org.springframework.test.web.servlet.MockMvc;
import tools.jackson.databind.JsonNode;
import tools.jackson.databind.json.JsonMapper;

@SpringBootTest(properties = "springdoc.api-docs.enabled=true")
@AutoConfigureMockMvc
@TestConstructor(autowireMode = TestConstructor.AutowireMode.ALL)
class UserContractTests {
    private static final String DOCS = "/v3/api-docs";
    private static final String USERS = "/api/users";
    private final MockMvc mvc;
    private final JsonMapper mapper;
    private final Environment environment;

    UserContractTests(MockMvc mvc, JsonMapper mapper, Environment environment) {
        this.environment = environment;
        this.mvc = mvc;
        this.mapper = mapper;
    }

    @Test
    void anonymousCannotReadTheContract() throws Exception {
        mvc.perform(get(DOCS)).andExpect(status().isUnauthorized());
    }

    @Test
    @WithMockUser(roles = "READER")
    void readerCannotReadTheContract() throws Exception {
        mvc.perform(get(DOCS)).andExpect(status().isForbidden());
    }

    @Test
    @WithMockUser(roles = "ADMIN")
    void createdLocationWorksUnderAContextPath() throws Exception {
        var context = "/tenant/console";
        var created = mvc.perform(post(context + USERS).contextPath(context).queryParam("source", "test")
                        .with(csrf()).contentType(MediaType.APPLICATION_JSON)
                        .content("{\"email\":\"location@example.org\"}"))
                .andExpect(status().isCreated()).andReturn().getResponse();
        var body = mapper.readTree(created.getContentAsByteArray());
        var location = created.getHeader("Location");
        assertThat(location).isEqualTo(context + USERS + "/" + body.get("id").asLong());
        var found = mvc.perform(get(location).contextPath(context))
                .andExpect(status().isOk()).andReturn().getResponse();
        assertThat(mapper.readTree(found.getContentAsByteArray())).isEqualTo(body);
    }

    @Test
    @WithMockUser(roles = "ADMIN")
    void publishedContractMatchesTheWireFormat() throws Exception {
        var response = mvc.perform(get(DOCS)).andExpect(status().isOk()).andReturn().getResponse();
        var spec = mapper.readTree(response.getContentAsByteArray());
        var collection = spec.get("paths").get(USERS);
        var item = spec.get("paths").get(USERS + "/{id}");
        var update = item.get("put");
        var fields = schema(spec, update.at("/requestBody/content/application~1json/schema"));
        assertThat(fields.get("required").values()).extracting(JsonNode::asString)
                .containsExactlyInAnyOrder("email", "enabled", "version");
        assertThat(fields.at("/properties/version/type").asString()).isEqualTo("integer");
        assertNumber(fields, "/properties/version/minimum", 0);
        assertThat(fields.at("/properties/enabled/type").asString()).isEqualTo("boolean");
        assertThat(update.at("/responses/400/content").has("application/problem+json")).isTrue();
        for (var operation : new JsonNode[]{collection.get("post"), update}) {
            var requestSchema = schema(spec, operation.at("/requestBody/content/application~1json/schema"));
            var email = requestSchema.at("/properties/email");
            assertNumber(email, "/minLength", 1);
            assertNumber(email, "/maxLength", 254);
        }
        var create = collection.get("post").get("responses");
        assertThat(create.has("200")).isFalse();
        assertThat(create.get("201").path("headers").has("Location")).isTrue();
        assertThat(create.get("401").has("content")).isFalse();
        assertThat(create.get("403").has("content")).isFalse();
        assertThat(item.get("delete").get("responses").has("204")).isTrue();
        assertThat(item.get("put").get("responses").has("409")).isTrue();
        assertThat(spec.at("/components/securitySchemes/basicAuth/scheme").asString()).isEqualTo("basic");
        assertThat(collection.get("post").at("/security/0").has("basicAuth")).isTrue();

        String request = "{\"email\":\"contract@example.org\"}";
        var created = mvc.perform(post(USERS).with(csrf()).contentType(MediaType.APPLICATION_JSON).content(request))
                .andExpect(status().isCreated()).andExpect(header().exists("Location")).andReturn().getResponse();
        var body = mapper.readTree(created.getContentAsByteArray());
        assertThat(created.getHeader("Location")).isEqualTo(USERS + "/" + body.get("id").asLong());
        var userSchema = schema(spec, create.get("201").at("/content/application~1json/schema"));
        assertThat(userSchema.get("properties").propertyNames()).containsExactlyInAnyOrderElementsOf(body.propertyNames());
        assertThat(body.propertyNames()).containsExactlyInAnyOrder("id", "email", "enabled", "version");

        var list = collection.get("get");
        assertThat(list.get("parameters").values()).extracting(p -> p.get("name").asString())
                .containsExactlyInAnyOrder("q", "enabled", "page", "size", "sort");
        var size = querySchema(list, "size");
        String pageable = "spring.data.web.pageable.";
        int defaultSize = environment.getRequiredProperty(pageable + "default-page-size", Integer.class);
        int maxSize = environment.getRequiredProperty(pageable + "max-page-size", Integer.class);
        assertNumber(size, "/default", defaultSize);
        assertNumber(size, "/maximum", maxSize);
        assertNumber(querySchema(list, "page"), "/default", 0);
        mvc.perform(get(USERS).param("size", Integer.toString(maxSize))).andExpect(status().isOk());
        mvc.perform(get(USERS).param("size", Integer.toString(maxSize + 1))).andExpect(status().isBadRequest());
        var sort = querySchema(list, "sort");
        assertThat(sort.get("default").asString()).isEqualTo("id,asc");
        assertThat(sort.get("enum").values()).extracting(JsonNode::asString)
                .containsExactlyInAnyOrder("id,asc", "id,desc", "enabled,asc", "enabled,desc", "email,asc", "email,desc");
        var pageSchema = schema(spec, list.at("/responses/200/content/application~1json/schema"));
        assertThat(schema(spec, pageSchema.at("/properties/content/items"))).isEqualTo(userSchema);
        var page = mvc.perform(get(USERS).param("q", "contract@example.org"))
                .andExpect(status().isOk()).andReturn().getResponse();
        var envelope = mapper.readTree(page.getContentAsByteArray());
        assertThat(pageSchema.get("properties").propertyNames())
                .containsExactlyInAnyOrderElementsOf(envelope.propertyNames());
        assertNumber(envelope, "/page/size", defaultSize);
        assertNumber(envelope, "/page/number", 0);
        assertThat(envelope.at("/content/0")).isEqualTo(body);
        var metadata = schema(spec, pageSchema.at("/properties/page"));
        assertThat(metadata.get("properties").propertyNames())
                .containsExactlyInAnyOrderElementsOf(envelope.get("page").propertyNames());

        var problem = schema(spec, create.at("/409/content/application~1problem+json/schema"));
        assertThat(problem.get("properties").has("status")).isTrue();
        mvc.perform(post(USERS).with(csrf()).contentType(MediaType.APPLICATION_JSON).content(request))
                .andExpect(status().isConflict()).andExpect(content().contentTypeCompatibleWith(MediaType.APPLICATION_PROBLEM_JSON))
                .andExpect(jsonPath("$.status").value(409));
    }

    private static void assertNumber(JsonNode root, String pointer, int expected) {
        var value = root.at(pointer);
        assertThat(value.isNumber()).as("Expected a number at %s", pointer).isTrue();
        assertThat(value.decimalValue()).as(pointer).isEqualByComparingTo(BigDecimal.valueOf(expected));
    }

    private static JsonNode querySchema(JsonNode operation, String name) {
        return operation.get("parameters").values().stream()
                .filter(parameter -> parameter.get("name").asString().equals(name))
                .findFirst().orElseThrow().get("schema");
    }

    private static JsonNode schema(JsonNode spec, JsonNode value) {
        if (!value.has("$ref")) return value;
        var ref = value.get("$ref").asString();
        assertThat(ref).startsWith("#/components/schemas/");
        return spec.at(ref.substring(1));
    }
}
