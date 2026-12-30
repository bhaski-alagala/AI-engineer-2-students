# PKI and Kubernetes certificate types

PKI (Public Key Infrastructure) uses public/private key pairs, certificates and Certificate Authorities (CAs) to establish trust.

```mermaid
flowchart TB
  CA[Cluster Certificate Authority] --> API[API server serving certificate]
  CA --> KUBELET[Kubelet client certificates]
  CA --> ADMIN[Administrator client certificate]
  CLIENT[kubectl] -->|validates server certificate| API
  API -->|validates client identity| CLIENT
```

## Common kubeadm files
Most kubeadm certificates are under `/etc/kubernetes/pki`.

| Certificate/key | Purpose |
|---|---|
| ca.crt / ca.key | Kubernetes cluster CA |
| apiserver.crt / apiserver.key | API server serving certificate |
| apiserver-kubelet-client.crt/key | API server authenticates to kubelets |
| front-proxy-ca.crt/key | Aggregation layer CA |
| front-proxy-client.crt/key | Front-proxy client identity |
| etcd/ | etcd server, peer and client certificates |
| sa.pub / sa.key | ServiceAccount token signing keys; not X.509 certificates |

## Server vs client certificates
- Server certificates prove server identity. SAN must include the DNS names/IP addresses clients use.
- Client certificates prove client identity to the API server.
- CA certificate is trusted by clients; its private key must be protected.

Inspect the public API server certificate:
```bash
sudo openssl x509 -in /etc/kubernetes/pki/apiserver.crt -noout -subject -issuer -dates -ext subjectAltName
```
Never display or share private key files.

## Exercise
Record subject, issuer, expiry and SAN entries. Explain why the API server IP must be in SAN.
