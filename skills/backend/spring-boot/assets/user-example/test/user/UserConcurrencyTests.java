package {packageName}.user;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.List;
import java.util.concurrent.*;
import java.util.function.Function;
import org.junit.jupiter.api.Test;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.dao.DataIntegrityViolationException;
import org.springframework.dao.OptimisticLockingFailureException;
import org.springframework.data.domain.PageRequest;
import org.springframework.test.context.TestConstructor;
import org.springframework.transaction.PlatformTransactionManager;
import org.springframework.transaction.support.TransactionTemplate;

@SpringBootTest
@TestConstructor(autowireMode = TestConstructor.AutowireMode.ALL)
class UserConcurrencyTests {
    private final UserService users;
    private final TransactionTemplate transaction;

    UserConcurrencyTests(UserService users, PlatformTransactionManager manager) {
        this.users = users;
        this.transaction = new TransactionTemplate(manager);
    }

    @Test
    void duplicateRegistrationCommitsOnlyOneRow() throws Exception {
        var gate = new CyclicBarrier(2);
        var results = race("dupe@example.org", "DUPE@example.org", email -> {
            await(gate);
            try {
                users.create(new CreateUserCmd(email));
                return "created";
            } catch (DataIntegrityViolationException ex) {
                return "duplicate";
            }
        });
        assertThat(results).containsExactlyInAnyOrder("created", "duplicate");
        var page = users.search("dupe@example.org", null, PageRequest.of(0, 10));
        assertThat(page.getTotalElements()).isEqualTo(1);
        assertThat(page.getContent().getFirst().email()).isEqualTo("dupe@example.org");
    }

    @Test
    void onlyOneTransactionCanCommitTheSameVersion() throws Exception {
        var initial = users.create(new CreateUserCmd("race@example.org"));
        var gate = new CyclicBarrier(2);
        var results = race("first@example.org", "second@example.org", email -> {
            try {
                return transaction.execute(status -> {
                    var observed = users.get(initial.id());
                    assertThat(observed.version()).isEqualTo(initial.version());
                    await(gate);
                    return users.update(initial.id(), new UpdateUserCmd(email, false, observed.version())).email();
                });
            } catch (OptimisticLockingFailureException ex) {
                return "conflict";
            }
        });
        var committed = users.get(initial.id());
        assertThat(committed.version()).isEqualTo(initial.version() + 1);
        assertThat(committed.email()).isIn("first@example.org", "second@example.org");
        assertThat(results).containsExactlyInAnyOrder("conflict", committed.email());
    }

    private static List<String> race(String left, String right, Function<String, String> action) throws Exception {
        try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
            var tasks = List.<Callable<String>>of(() -> action.apply(left), () -> action.apply(right));
            var results = executor.invokeAll(tasks, 15, TimeUnit.SECONDS);
            return List.of(results.getFirst().get(), results.getLast().get());
        }
    }

    private static void await(CyclicBarrier gate) {
        try {
            gate.await(5, TimeUnit.SECONDS);
        } catch (InterruptedException ex) {
            Thread.currentThread().interrupt();
            throw new AssertionError(ex);
        } catch (BrokenBarrierException | TimeoutException ex) {
            throw new AssertionError(ex);
        }
    }
}
