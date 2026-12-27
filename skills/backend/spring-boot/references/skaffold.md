# Skaffold and OpenShift

## Kubernetes and OpenShift with Skaffold and Kustomize Overlays

One set of manifests deploys to a local cluster, any Kubernetes and OpenShift. Nothing in git names a cluster, host, registry, namespace or secret value: what differs per environment comes from an overlay or a Skaffold flag.

```
deploy/
  base/                   plain Kubernetes, valid anywhere: Deployments, Services, ConfigMaps, PVCs, probes,
                          resources, app.kubernetes.io/* labels. No Route, Ingress, host, registry or secret value.
  overlays/
    local/                default: kind, minikube, Docker Desktop (port forwarding)
    openshift/            + Routes without spec.host (OpenShift generates one), Topology labels
    kubernetes/           + Ingresses without host (an environment overlay sets it)
  environments/
    example/              committed: how an environment overlay looks
    <env>/                git-ignored (deploy/environments/* with !deploy/environments/example/): host, TLS, settings
  ensure-secrets.sh       Skaffold before-deploy hook: creates missing Secrets
skaffold.yaml
```

- An overlay starts from `../../base` and adds only what its target needs. An environment overlay starts from one overlay and patches only what that environment needs.
- Use only kustomize features that Skaffold's kustomize, `kubectl -k` and `oc -k` all support (kustomize 3.8): `resources`, `patches` (a file, or inline JSON 6902 with `target`), `configMapGenerator`, `secretGenerator`. Do not use `labels`, `replacements` or `components`; write labels on the objects.
- Never put `namespace:` in a manifest or kustomization: it comes from `-n` or the current context.
- Selectors stay `app: <name>`. A selector cannot be changed later, so never add labels to it.
- Runtime settings live in a ConfigMap in `base`, with defaults that hold inside any cluster (Service names, not hosts).
- Secrets are referenced by name only. The before-deploy hook creates each missing one with a random value (`openssl rand -hex 16`) in the deploy's namespace and context (`$SKAFFOLD_NAMESPACES`, `$SKAFFOLD_KUBE_CONTEXT`). It never changes an existing Secret, because PostgreSQL keeps the password of its first start. An environment with its own secret management creates them before the first deploy.

```yaml
# skaffold.yaml
apiVersion: skaffold/v4beta13
kind: Config
metadata:
  name: user-service
build:
  artifacts:
    - image: user-service          # bare name in the manifests; the registry comes only from --default-repo
      jib: {}                      # no container engine needed; or buildpacks / spring-boot:build-image
  tagPolicy:
    gitCommit: {}
manifests:
  kustomize:
    paths:
      - '{{ default "deploy/overlays/local" .DEPLOY_OVERLAY }}'
deploy:
  kubectl:
    hooks:
      before:
        - host:
            command: ["sh", "deploy/ensure-secrets.sh"]
            os: [darwin, linux]
portForward:                       # local profile only
  - resourceType: service
    resourceName: user-service
    port: 80
    localPort: 8080
profiles:
  - name: openshift
    patches:
      - op: replace
        path: /manifests/kustomize/paths/0
        value: '{{ default "deploy/overlays/openshift" .DEPLOY_OVERLAY }}'
      - op: remove
        path: /portForward
  - name: kubernetes
    patches:
      - op: replace
        path: /manifests/kustomize/paths/0
        value: '{{ default "deploy/overlays/kubernetes" .DEPLOY_OVERLAY }}'
      - op: remove
        path: /portForward
```

```bash
skaffold dev                                                              # local cluster, watch loop
skaffold run -p openshift --default-repo=quay.io/<org> -n <namespace>     # or -p kubernetes
DEPLOY_OVERLAY=deploy/environments/<env> skaffold run -p openshift ...    # an environment overlay
skaffold delete -p openshift -n <namespace>
```

Advise for the target platform, not the local default. Before giving deployment steps, check the target (`kubectl config current-context`; on OpenShift `oc whoami --show-server`). On OpenShift, services are exposed through Routes with `-p openshift`; port forwarding fits only a local cluster.

CI renders every overlay and the example environment, so a broken patch fails the build, not the deploy:

```bash
for dir in deploy/overlays/* deploy/environments/example; do
  echo "== $dir"; kustomize build "$dir" > /dev/null
done
```
