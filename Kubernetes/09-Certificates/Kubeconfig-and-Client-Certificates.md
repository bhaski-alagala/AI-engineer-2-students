# kubeconfig and client certificates

A kubeconfig tells kubectl which API endpoint to contact, which CA to trust, which credentials to present and which context (cluster + user + namespace) to use.

```bash
kubectl config get-contexts
kubectl config current-context
kubectl config view --minify
```

A kubeconfig may authenticate using client certificates, bearer tokens, exec credential plugins or other supported mechanisms.

## Client certificate identity
In certificate-based authentication, the certificate subject can provide a username (commonly CN) and groups (commonly O). RBAC then authorises the identity.

## Security
- Treat kubeconfig as a password.
- Do not copy cluster-admin kubeconfig to every student.
- Prefer short-lived credentials and external identity integration for mature environments.
- Store CA private keys securely; consider an external CA.

## Exercise
Create a separate least-privilege user for a training namespace. Verify access using kubectl auth can-i.
