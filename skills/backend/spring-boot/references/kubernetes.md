# Kubernetes deployments

## Kubernetes Deployment

### ConfigMap and Secret

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: user-service-config
data:
  SPRING_DATASOURCE_URL: "jdbc:postgresql://postgres-service:5432/mydb"
  MANAGEMENT_ENDPOINTS_WEB_EXPOSURE_INCLUDE: "health"
  SERVER_SHUTDOWN: "graceful"
```

Configure datasource credentials via Kubernetes Secrets mounted as environment variables or using Config Tree (see below).

### Config Tree for Mounted Secrets

Instead of env vars, read secrets from mounted files using Config Tree (more secure — secrets don't leak via `/proc/environ`):

```yaml
# application.yml
spring:
  config:
    import: "optional:configtree:/run/secrets/"
```

With a Kubernetes Secret mounted at `/run/secrets/`, each key becomes a file. Spring Boot reads the file content as the property value.

```yaml
# Kubernetes volume mount for Config Tree
spec:
  containers:
  - name: app
    volumeMounts:
    - name: secrets
      mountPath: /run/secrets
      readOnly: true
  volumes:
  - name: secrets
    secret:
      secretName: user-service-secrets
```

### Deployment Manifest

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: user-service
spec:
  replicas: 2
  selector:
    matchLabels:
      app: user-service
  template:
    metadata:
      labels:
        app: user-service
    spec:
      containers:
      - name: user-service
        image: user-service:1.0.0
        ports:
        - containerPort: 8080
        envFrom:
        - configMapRef:
            name: user-service-config
        - secretRef:
            name: user-service-secrets
        env:
        - name: SPRING_PROFILES_ACTIVE
          value: "kubernetes"
        - name: JAVA_TOOL_OPTIONS
          value: "-XX:MaxRAMPercentage=75.0"
        livenessProbe:
          httpGet:
            path: /actuator/health/liveness
            port: 8080
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /actuator/health/readiness
            port: 8080
          initialDelaySeconds: 15
          periodSeconds: 5
        startupProbe:
          httpGet:
            path: /actuator/health/liveness
            port: 8080
          initialDelaySeconds: 10
          periodSeconds: 5
          failureThreshold: 20
        lifecycle:
          preStop:
            exec:
              command: ["sh", "-c", "sleep 10"]
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "1Gi"
      securityContext:
        runAsNonRoot: true
        runAsUser: 1000
---
apiVersion: v1
kind: Service
metadata:
  name: user-service
spec:
  selector:
    app: user-service
  ports:
  - port: 80
    targetPort: 8080
  type: ClusterIP
```

### Optional Prometheus scraping

For a protected metrics endpoint, add the [Prometheus registry](telemetry-examples.md), set `MANAGEMENT_ENDPOINTS_WEB_EXPOSURE_INCLUDE` to `health,prometheus` and configure the scraper's access. Add the following under the Deployment's `spec.template.metadata` only when the scraper honors these annotations.

```yaml
annotations:
  prometheus.io/scrape: "true"
  prometheus.io/port: "8080"
  prometheus.io/path: "/actuator/prometheus"
```

### Stack Dependencies in the Same Namespace (PostgreSQL, Keycloak)

When the API's own database and identity provider are deployed next to it, give them the same three probes as the API. Otherwise a redeploy routes traffic to a pod that is not ready yet, or the API connects before the database listens.

```yaml
# PostgreSQL: data on a PVC; pg_isready over TCP (during the first initdb the server listens only on the Unix socket)
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: postgres
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: postgres
spec:
  strategy:
    type: Recreate            # ReadWriteOnce: the old pod releases the volume before the new one mounts it
  selector:
    matchLabels:
      app: postgres
  template:
    metadata:
      labels:
        app: postgres
    spec:
      containers:
        - name: postgres
          image: postgres:18
          env:
            - name: POSTGRES_DB
              valueFrom:
                secretKeyRef: { name: postgres, key: database }
            - name: POSTGRES_USER
              valueFrom:
                secretKeyRef: { name: postgres, key: username }
            - name: POSTGRES_PASSWORD
              valueFrom:
                secretKeyRef: { name: postgres, key: password }
          startupProbe:         # every 2 s, so the database is ready before the API's first connection
            exec:
              command: ["sh", "-c", 'pg_isready -h 127.0.0.1 -U "$POSTGRES_USER" -d "$POSTGRES_DB"']
            initialDelaySeconds: 2
            periodSeconds: 2
            failureThreshold: 60
          readinessProbe:
            exec:
              command: ["sh", "-c", 'pg_isready -h 127.0.0.1 -U "$POSTGRES_USER" -d "$POSTGRES_DB"']
            periodSeconds: 10
          livenessProbe:
            exec:
              command: ["sh", "-c", 'pg_isready -h 127.0.0.1 -U "$POSTGRES_USER" -d "$POSTGRES_DB"']
            periodSeconds: 10
            timeoutSeconds: 5
            failureThreshold: 6
          volumeMounts:
            - name: data
              mountPath: /var/lib/postgresql      # postgres:18 and later; /var/lib/postgresql/data before 18
      volumes:
        - name: data
          persistentVolumeClaim:
            claimName: postgres
```

Without a volume, every `skaffold run` or `kubectl apply` that replaces the pod starts with an empty database.

```yaml
# Keycloak: health endpoints are off by default and live on the management port 9000, not 8080
env:
  - name: KC_HEALTH_ENABLED
    value: "true"
  - name: KC_PROXY_HEADERS          # behind a Route/Ingress/proxy: build https URLs from X-Forwarded-*
    value: xforwarded
startupProbe:                       # start plus realm import takes about 30 s
  httpGet: { path: /health/started, port: 9000 }
  initialDelaySeconds: 30
  periodSeconds: 5
  failureThreshold: 24
readinessProbe:                     # without it, token requests fail for seconds after every redeploy
  httpGet: { path: /health/ready, port: 9000 }
  periodSeconds: 5
livenessProbe:
  httpGet: { path: /health/live, port: 9000 }
  periodSeconds: 10
```

Do not set `KC_HOSTNAME` when the public host is generated (an OpenShift Route without `spec.host`). Keycloak then builds every URL, the token issuer included, from the host the request came through. The API validates tokens against the JWK set inside the cluster (`http://keycloak:8080/realms/<realm>/protocol/openid-connect/certs`), not through the public host.

**Prove a probe can fail.** A probe or healthcheck that always passes is worse than none. After adding one, watch the service start: the probe must report failures before the service is up (`kubectl get events --field-selector type=Warning`, or `podman inspect --format '{{json .State.Health}}' <container>`), and the pods that depend on it must show no restarts.

### Ingress TLS with cert-manager

cert-manager automatically provisions and renews TLS certificates on Kubernetes.

```yaml
# ClusterIssuer for Let's Encrypt
apiVersion: cert-manager.io/v1
kind: ClusterIssuer
metadata:
  name: letsencrypt-prod
spec:
  acme:
    server: https://acme-v02.api.letsencrypt.org/directory
    email: admin@example.com
    privateKeySecretRef:
      name: letsencrypt-prod-key
    solvers:
    - http01:
        ingress:
          class: nginx
```

```yaml
# Ingress with automatic TLS
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: user-service-ingress
  annotations:
    cert-manager.io/cluster-issuer: "letsencrypt-prod"
spec:
  ingressClassName: nginx
  tls:
  - hosts:
    - api.example.com
    secretName: user-service-tls
  rules:
  - host: api.example.com
    http:
      paths:
      - path: /api/users
        pathType: Prefix
        backend:
          service:
            name: user-service
            port:
              number: 80
```

cert-manager creates and renews the `user-service-tls` Secret automatically. For end-to-end TLS (not just ingress termination), mount the same Secret into the pod and configure Spring Boot SSL Bundles with `reload-on-update: true` (see security reference).

### Certificate for mTLS between services

```yaml
# cert-manager Certificate for pod-level TLS
apiVersion: cert-manager.io/v1
kind: Certificate
metadata:
  name: user-service-cert
spec:
  secretName: user-service-tls-pod
  issuerRef:
    name: internal-ca
    kind: ClusterIssuer
  dnsNames:
  - user-service
  - user-service.default.svc.cluster.local
  duration: 720h
  renewBefore: 48h
```

```yaml
# Mount into pod for Spring Boot SSL Bundle
spec:
  containers:
  - name: user-service
    volumeMounts:
    - name: tls-certs
      mountPath: /etc/ssl/certs
      readOnly: true
  volumes:
  - name: tls-certs
    secret:
      secretName: user-service-tls-pod
```

## Graceful Shutdown

```yaml
# application.yml - required for zero-downtime K8s rolling updates
server:
  shutdown: graceful

spring:
  lifecycle:
    timeout-per-shutdown-phase: 30s
```

```yaml
# Kubernetes - add preStop hook to allow deregistration
spec:
  containers:
  - name: app
    lifecycle:
      preStop:
        exec:
          command: ["sh", "-c", "sleep 10"]
```
