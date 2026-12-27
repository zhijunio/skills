package {packageName}.user;

import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;

interface UserRepository extends JpaRepository<UserEntity, Long> {
    Page<UserEntity> findByEmailContainingIgnoreCase(String q, Pageable pageable);
    Page<UserEntity> findByEmailContainingIgnoreCaseAndEnabled(String q, boolean enabled, Pageable pageable);
}
