# Kubernetes YAML examples

Reusable manifests for classroom practice. Apply examples in a disposable namespace and clean them up after the exercise.

Suggested folders:
- pods/
- deployments/
- services/
- ingress/
- storage/
- helm/

Use `kubectl apply --dry-run=client -f <file>` for basic client-side validation. Use server-side dry run where supported to validate against the API server.

Never place production credentials in example YAML. Pin image versions and include resource requests/limits in workload examples.
