# 13 — Student projects

Complete projects in increasing difficulty. Each should include a diagram, manifests, verification output, troubleshooting notes and explanation.

1. **Deploy Nginx** — Pod, Deployment, Service and NodePort.
2. **Deploy Python app** — build image, push to registry, deploy with health probes.
3. **Deploy Django app** — Deployment, Service, ConfigMap, Secret, Ingress and PVC where needed.
4. **Deploy PostgreSQL** — StatefulSet or maintained operator, persistent storage, credentials and backup plan.
5. **Capstone: Student portal** — multi-tier app, NetworkPolicies, RBAC, monitoring and GitOps.

## Project rules
- Use a dedicated namespace.
- Never commit secrets or kubeconfig.
- Pin image versions.
- Add CPU/memory requests and limits.
- Add health probes.
- Explain storage and backup decisions.
- Include cleanup instructions.
