package {packageName};

import static com.tngtech.archunit.core.domain.JavaModifier.*;
import static com.tngtech.archunit.lang.syntax.ArchRuleDefinition.classes;
import static org.assertj.core.api.Assertions.assertThat;

import com.enofex.taikai.Taikai;
import com.enofex.taikai.checks.RequiredFilesCheck;
import com.enofex.taikai.core.ClassCriteria;
import com.enofex.taikai.exports.MetricsMarkdownExport;
import com.enofex.taikai.java.ImportsConfigurer;
import com.tngtech.archunit.core.domain.Dependency;
import com.tngtech.archunit.core.domain.JavaClass;
import com.tngtech.archunit.core.domain.JavaClasses;
import com.tngtech.archunit.core.domain.JavaMethod;
import com.tngtech.archunit.core.importer.ClassFileImporter;
import com.tngtech.archunit.core.importer.ImportOption;
import com.tngtech.archunit.lang.ArchCondition;
import com.tngtech.archunit.lang.ConditionEvents;
import com.tngtech.archunit.lang.SimpleConditionEvent;
import java.lang.reflect.Array;
import java.util.Calendar;
import java.util.Date;
import java.io.IOException;
import java.io.UncheckedIOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.ArrayList;
import java.util.UUID;
import java.util.regex.Pattern;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.Order;
import org.junit.jupiter.api.Test;
import org.slf4j.Logger;
import org.springframework.stereotype.Service;

@Order(1)
class ArchUnitTests {
    private static final String BASE_PACKAGE = ArchUnitTests.class.getPackageName();
    private static JavaClasses importedClasses;

    @BeforeAll
    static void setup() {
        importedClasses = new ClassFileImporter()
                .withImportOption(ImportOption.Predefined.DO_NOT_INCLUDE_TESTS)
                .importPackages(BASE_PACKAGE);
    }

    private Taikai taikai() {
        return Taikai.builder()
                .namespace(BASE_PACKAGE)
                .java(java -> java.noUsageOfDeprecatedAPIs()
                        .methodsShouldNotDeclareGenericExceptions()
                        .utilityClassesShouldBeFinalAndHavePrivateConstructor()
                        .imports(ImportsConfigurer::shouldHaveNoCycles)
                        .naming(naming -> naming.fieldsShouldNotMatch(".*(List|Set|Map)$")
                                .constantsShouldFollowConventions()
                                .interfacesShouldNotHavePrefixI()))
                .logging(logging ->
                        logging.loggersShouldFollowConventions(Logger.class, "LOG", List.of(PRIVATE, STATIC, FINAL)))
                .test(test -> test.junit(
                        junit -> junit.classesShouldBePackagePrivate(ClassCriteria.simpleNameMatching(".*Test(s)"))
                                .classesShouldNotBeAnnotatedWithDisabled()
                                .methodsShouldNotBeAnnotatedWithDisabled()))
                .jpa(jpa -> jpa.entities(entities -> entities.shouldBePackagePrivate()
                        .idsShouldNotBeOfType(ClassCriteria.type(UUID.class))
                        .shouldHaveFieldAnnotatedWithVersion()
                        .fieldsShouldNotBeOfType(ClassCriteria.type(Date.class)
                                .or(ClassCriteria.assignableTo(Date.class))
                                .or(ClassCriteria.type(Calendar.class))
                                .or(ClassCriteria.assignableTo(Calendar.class)))
                        .namesShouldMatch(".+Entity")))
                .spring(spring -> spring.noAutowiredFields()
                        .noSelfInvocationOfProxiedMethods()
                        .boot(boot -> boot.applicationClassShouldResideInPackage(BASE_PACKAGE))
                        .configurations(c -> c.namesShouldMatch(".+Config"))
                        .controllers(controllers -> controllers
                                // .shouldBeAnnotatedWithRestController()
                                .namesShouldEndWithController()
                                .shouldNotDependOnOtherControllers()
                                .shouldBePackagePrivate())
                        .services(services -> services.shouldBeAnnotatedWithService()
                                .shouldNotDependOnControllers()
                                .namesShouldMatch(".+Service(Impl)?"))
                        .repositories(repositories -> repositories
                                .shouldBePackagePrivate()
                                .shouldNotDependOnServices()
                                .namesShouldEndWithRepository())
                        .transactional(transactional -> transactional
                                .methodsShouldBePublic()
                                .shouldNotBeSelfInvoked()
                                .shouldNotBeUsedInControllers()))
                .discoverExports(exports -> exports.configure(
                        MetricsMarkdownExport.class, MetricsMarkdownExport.file("target/taikai/metrics/METRICS.md")))
                .discoverChecks(checks -> checks.configure(
                        RequiredFilesCheck.class, RequiredFilesCheck.files("README.md", "AGENTS.md", "renovate.json")))
                .build();
    }

    @Test
    void shouldFollowArchitectureRules() {
        taikai().checkAll();
    }

    @Test
    void exportTaikaiMetrics() {
        taikai().export();
    }

    @Test
    void controllersShouldNotDependOnPersistenceEntrypoints() {
        List<String> violations = new ArrayList<>();
        for (JavaClass controller : importedClasses) {
            if (!isController(controller)) continue;
            controller.getDirectDependenciesFromSelf().stream()
                    .map(Dependency::getTargetClass)
                    .filter(ArchUnitTests::isPersistenceEntrypoint)
                    .forEach(target -> violations.add(controller.getName() + " depends on " + target.getName()));
        }
        assertThat(violations).isEmpty();
    }

    @Test
    void controllersShouldNotExposePersistenceOrSpringDataPageTypes() {
        List<String> violations = new ArrayList<>();
        for (JavaClass controller : importedClasses) {
            if (!isController(controller)) continue;
            for (var method : controller.getAllMethods()) {
                if (!isMapped(method)) continue;
                for (var type : method.getReturnType().getAllInvolvedRawTypes()) {
                    while (type.isArray()) type = type.getComponentType();
                    if (type.isAssignableTo("org.springframework.data.domain.Slice")
                            || type.isAssignableTo("org.springframework.data.domain.Page")
                            || isEntity(type)) {
                        violations.add(method.getFullName() + " exposes " + type.getName());
                    }
                }
            }
        }
        assertThat(violations).isEmpty();
    }

    @Test
    void modulesShouldNotDependOnOtherModulesPersistenceTypes() {
        List<String> violations = new ArrayList<>();
        for (JavaClass source : importedClasses) {
            if (!source.getPackageName().startsWith(BASE_PACKAGE + ".")) continue;
            source.getDirectDependenciesFromSelf().stream()
                    .map(Dependency::getTargetClass)
                    .filter(target -> target.getPackageName().startsWith(BASE_PACKAGE + "."))
                    .filter(ArchUnitTests::isPersistenceType)
                    .filter(target -> !moduleOf(source).equals(moduleOf(target)))
                    .forEach(target -> violations.add(source.getName() + " depends on " + target.getName()));
        }
        assertThat(violations).isEmpty();
    }

    private static boolean isMapped(JavaMethod method) {
        String mapping = "org.springframework.web.bind.annotation.RequestMapping";
        return method.isAnnotatedWith(mapping) || method.isMetaAnnotatedWith(mapping);
    }

    @Test
    void handlersShouldNotAcceptEntities() {
        List<String> violations = new ArrayList<>();
        for (var controller : importedClasses) {
            if (!isController(controller)) continue;
            for (var method : controller.getAllMethods()) {
                if (!isMapped(method)) continue;
                for (var parameter : method.getParameterTypes()) {
                    for (var type : parameter.getAllInvolvedRawTypes()) {
                        while (type.isArray()) type = type.getComponentType();
                        if (isEntity(type)) violations.add(method.getFullName() + " accepts " + type.getName());
                    }
                }
            }
        }
        assertThat(violations).isEmpty();
    }

    private static boolean isService(JavaClass type) {
        return type.isAnnotatedWith(Service.class) || type.isMetaAnnotatedWith(Service.class)
                || (type.isInterface() && type.getSimpleName().endsWith("Service"));
    }

    @Test
    void servicesShouldNotDependOnHttp() {
        List<String> violations = new ArrayList<>();
        for (var service : importedClasses) {
            if (!isService(service)) continue;
            for (var dependency : service.getDirectDependenciesFromSelf()) {
                String name = dependency.getTargetClass().getName();
                if (name.startsWith("jakarta.servlet.") || name.startsWith("org.springframework.http.")
                        || name.startsWith("org.springframework.web.")) {
                    violations.add(dependency.getDescription());
                }
            }
        }
        assertThat(violations).isEmpty();
    }

    @Test
    void servicesShouldUseBoundConfiguration() {
        List<String> violations = new ArrayList<>();
        for (var service : importedClasses) {
            if (!isService(service)) continue;
            for (var call : service.getMethodCallsFromSelf()) {
                if (call.getTargetOwner().isEquivalentTo(System.class) && call.getName().equals("getenv")) {
                    violations.add(call.getDescription());
                }
            }
        }
        assertThat(violations).isEmpty();
    }

    private static boolean isController(JavaClass type) {
        return type.isAnnotatedWith("org.springframework.stereotype.Controller")
                || type.isMetaAnnotatedWith("org.springframework.stereotype.Controller");
    }

    @Test
    void mvcApiShouldHaveGlobalRestControllerAdvice() {
        if (importedClasses.stream().noneMatch(type ->
                type.isAnnotatedWith("org.springframework.web.bind.annotation.RestController")
                        || type.isMetaAnnotatedWith("org.springframework.web.bind.annotation.RestController"))) return;
        String advice = "org.springframework.web.bind.annotation.RestControllerAdvice";
        var selectors = List.of("value", "basePackages", "basePackageClasses", "assignableTypes", "annotations");
        boolean global = importedClasses.stream()
                .flatMap(type -> type.tryGetAnnotationOfType(advice).stream())
                .anyMatch(annotation -> selectors.stream()
                        .allMatch(key -> annotation.get(key).map(value -> Array.getLength(value) == 0).orElse(true)));
        assertThat(global).as("MVC APIs require unscoped @RestControllerAdvice").isTrue();
    }

    @Test
    void mybatisPlusEntitiesShouldDeclareVersionField() {
        classes()
                .that()
                .areAnnotatedWith("com.baomidou.mybatisplus.annotation.TableName")
                .should(new ArchCondition<>("declare a MyBatis-Plus @Version field") {
                    @Override
                    public void check(JavaClass entity, ConditionEvents events) {
                        boolean hasVersion = entity.getAllFields().stream()
                                .anyMatch(field -> field.isAnnotatedWith(
                                        "com.baomidou.mybatisplus.annotation.Version"));
                        String message = entity.getName() + " must declare a MyBatis-Plus @Version field";
                        events.add(hasVersion
                                ? SimpleConditionEvent.satisfied(entity, message)
                                : SimpleConditionEvent.violated(entity, message));
                    }
                })
                .allowEmptyShould(true)
                .check(importedClasses);
    }

    @Test
    void mybatisPlusEntitiesShouldFollowEntityConventions() {
        classes()
                .that()
                .areAnnotatedWith("com.baomidou.mybatisplus.annotation.TableName")
                .should(new ArchCondition<>("end with Entity and not use UUID as the primary key") {
                    @Override
                    public void check(JavaClass entity, ConditionEvents events) {
                        boolean hasUuidId = entity.getAllFields().stream()
                                .filter(field -> field.getName().equals("id")
                                        || field.isAnnotatedWith("com.baomidou.mybatisplus.annotation.TableId"))
                                .anyMatch(field -> field.getRawType().getName().equals(UUID.class.getName()));
                        boolean validName = entity.getSimpleName().endsWith("Entity");
                        List<String> violations = new ArrayList<>();
                        if (!validName) violations.add("name must end with Entity");
                        if (hasUuidId) violations.add("primary key must not use UUID");
                        String message = entity.getName() + " violates MyBatis-Plus entity conventions: "
                                + String.join(", ", violations);
                        events.add(violations.isEmpty()
                                ? SimpleConditionEvent.satisfied(entity, message)
                                : SimpleConditionEvent.violated(entity, message));
                    }
                })
                .allowEmptyShould(true)
                .check(importedClasses);
    }

    @Test
    void lombokShouldNotBeUsed() {
        Pattern lombokSourceUsage = Pattern.compile("(?m)^\\s*(import\\s+(static\\s+)?lombok\\.|@lombok\\.)");
        try (var sources = Files.walk(Path.of("src"))) {
            for (Path source : sources.filter(path -> path.toString().endsWith(".java")).toList()) {
                assertThat(lombokSourceUsage.matcher(Files.readString(source)).find())
                        .as("Lombok usage in %s", source)
                        .isFalse();
            }
            String pom = Files.readString(Path.of("pom.xml"));
            assertThat(pom.contains("<groupId>org.projectlombok</groupId>")
                            || pom.contains("<artifactId>lombok</artifactId>"))
                    .as("Lombok dependency in pom.xml")
                    .isFalse();
        } catch (IOException exception) {
            throw new UncheckedIOException(exception);
        }
    }


    @Test
    void serviceImplementationsShouldStayInsideTheirModule() {
        classes()
                .that()
                .areAnnotatedWith(Service.class)
                .should(new ArchCondition<>("only be accessed from same module") {
                    @Override
                    public void check(JavaClass service, ConditionEvents events) {
                        String serviceModule = moduleOf(service);
                        for (Dependency dependency : service.getDirectDependenciesToSelf()) {
                            JavaClass origin = dependency.getOriginClass();
                            String originModule = moduleOf(origin);
                            if (!serviceModule.equals(originModule)) {
                                String message =
                                        origin.getName() + " accesses " + service.getName() + " from another module";
                                events.add(SimpleConditionEvent.violated(dependency, message));
                            }
                        }
                    }
                })
                .allowEmptyShould(true)
                .check(importedClasses);
    }

    private static String moduleOf(JavaClass clazz) {
        String pkg = clazz.getPackageName();
        if (!pkg.startsWith(BASE_PACKAGE + ".")) return pkg;
        return pkg.substring(BASE_PACKAGE.length() + 1).split("\\.", 2)[0];
    }

    private static boolean isPersistenceType(JavaClass type) {
        return isEntity(type) || isPersistenceEntrypoint(type);
    }

    private static boolean isPersistenceEntrypoint(JavaClass type) {
        if (type.isAssignableTo("org.springframework.data.repository.Repository")
                || type.isAssignableTo("com.baomidou.mybatisplus.core.mapper.BaseMapper")
                || type.isAnnotatedWith("org.apache.ibatis.annotations.Mapper")
                || type.isAnnotatedWith("org.springframework.stereotype.Repository")
                || type.isMetaAnnotatedWith("org.springframework.stereotype.Repository")) return true;
        String pkg = type.getPackageName();
        return (type.isInterface() || pkg.equals(BASE_PACKAGE) || pkg.startsWith(BASE_PACKAGE + "."))
                && (type.getSimpleName().endsWith("Repository") || type.getSimpleName().endsWith("Mapper"));
    }

    private static boolean isEntity(JavaClass type) {
        return type.isAnnotatedWith("jakarta.persistence.Entity")
                || type.isAnnotatedWith("com.baomidou.mybatisplus.annotation.TableName");
    }
}
