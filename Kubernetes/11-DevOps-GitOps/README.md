# 11 — DevOps and GitOps

## Lessons
- [GitOps concepts](./GitOps.md)
- [Argo CD](./ArgoCD.md)

Typical flow:
1. Developer commits application changes.
2. CI tests code, builds an image and pushes it to a registry.
3. Deployment configuration is updated in Git.
4. Argo CD detects the change and reconciles the cluster.
5. Team reviews health and deployment history.

Never store plaintext credentials in Git.
