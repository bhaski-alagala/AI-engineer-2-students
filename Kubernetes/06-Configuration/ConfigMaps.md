# ConfigMaps

ConfigMaps store non-confidential configuration. They can be exposed as environment variables or mounted as files.

```bash
kubectl create configmap app-settings --from-literal=APP_MODE=training
kubectl get configmap app-settings -o yaml
```

Pod fragment:
```yaml
envFrom:
  - configMapRef:
      name: app-settings
```

Changing a ConfigMap does not always update environment variables in already-running containers. Plan a rollout when configuration changes.

## Exercise
Create a ConfigMap, inject it into a Pod and verify the variable inside the container.
