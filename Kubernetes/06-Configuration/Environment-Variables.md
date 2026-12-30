# Environment variables

Environment variables pass configuration into containers. Kubernetes can set values directly or load them from ConfigMaps and Secrets.

```yaml
env:
  - name: APP_MODE
    value: training
  - name: LOG_LEVEL
    valueFrom:
      configMapKeyRef:
        name: app-settings
        key: LOG_LEVEL
```

Verify:
```bash
kubectl exec <pod-name> -- printenv
```

Avoid credentials directly in Pod manifests. Use Secret references and restrict access.

## Exercise
Configure APP_MODE=training using a ConfigMap and verify it inside the Pod.
