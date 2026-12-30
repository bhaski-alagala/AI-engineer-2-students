# Secrets

Kubernetes Secrets are intended for confidential values, but base64 encoding is **not encryption**. Protect access with RBAC and consider encryption at rest and an external secret-management process for sensitive clusters.

Create a lab-only Secret:
```bash
kubectl create secret generic demo-secret --from-literal=username=student
kubectl describe secret demo-secret
```

Do not put real values in command history, committed manifests, screenshots or classroom recordings. For GitOps, use a secure secret workflow such as an external secret manager or an encrypted-secret solution reviewed by the administrator.

## Exercise
Create a temporary Secret, mount it into a test Pod and remove both. Explain why base64 is not encryption.
