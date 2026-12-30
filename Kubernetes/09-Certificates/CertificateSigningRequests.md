# CertificateSigningRequests (CSR)

A CertificateSigningRequest is a Kubernetes API object used to request a certificate. A signer determines whether it can be approved and signed. Approval alone does not issue a certificate; a signer must sign it.

```bash
kubectl get csr
kubectl describe csr <csr-name>
kubectl get csr <csr-name> -o yaml
```

## Learning flow
1. Generate a private key and CSR with OpenSSL in a disposable lab.
2. Create a Kubernetes CSR object containing the base64-encoded request.
3. Set an appropriate signerName and usages.
4. Review the identity and purpose carefully.
5. Approve only if trusted and authorised.
6. Retrieve the issued certificate and verify it against the correct CA.

Never blindly approve CSRs. The subject and groups can grant powerful identities. Do not use system:masters for student exercises.

## Exercise
Inspect a sample CSR and explain its signer, usages, subject and approval status.

Reference: https://kubernetes.io/docs/reference/access-authn-authz/certificate-signing-requests/
