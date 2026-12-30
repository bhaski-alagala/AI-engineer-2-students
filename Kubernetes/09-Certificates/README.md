# 09 — Kubernetes certificates and PKI

Kubernetes uses TLS and public-key infrastructure to authenticate and protect communication between components and users.

## Lessons
- [PKI and certificate types](./PKI-and-Certificate-Types.md)
- [kubeconfig and client certificates](./Kubeconfig-and-Client-Certificates.md)
- [CertificateSigningRequests](./CertificateSigningRequests.md)
- [Certificate inspection and renewal](./Certificate-Renewal-and-Inspection.md)
- [OpenSSL certificate lab](./Certificate-Lab-OpenSSL.md)

| Topic | What students learn |
|---|---|
| CA | Root of trust that signs certificates |
| Server certificate | Proves API endpoint identity |
| Client certificate | Identifies a client |
| SAN | DNS names/IP addresses a certificate is valid for |
| CN and O | Subject fields; can map to username/groups |
| kubeconfig | Cluster endpoint, credentials and context |
| CSR API | Requesting certificate signing |
| Renewal/rotation | Replacing credentials before expiry |
| Trust chain | How a client validates the issuing CA |

Also compare X.509 certificates with ServiceAccount tokens (JWT-style bearer credentials). They are different authentication mechanisms and should not be confused.

Never commit private keys, kubeconfigs, tokens or sensitive certificates to Git.

References: https://kubernetes.io/docs/setup/best-practices/certificates/ and https://kubernetes.io/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/
