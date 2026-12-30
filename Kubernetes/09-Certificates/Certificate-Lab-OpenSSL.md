# Certificate lab — OpenSSL foundations

This lab teaches the building blocks behind Kubernetes TLS. Use a disposable directory and never use the cluster CA private key for this exercise.

## 1. Create a lab CA
```bash
mkdir -p ~/k8s-pki-lab && cd ~/k8s-pki-lab
openssl genrsa -out lab-ca.key 4096
openssl req -x509 -new -nodes -key lab-ca.key -sha256 -days 30 \
  -out lab-ca.crt -subj "/CN=Student-Lab-CA"
```

## 2. Create a server key and CSR
```bash
openssl genrsa -out demo-server.key 2048
openssl req -new -key demo-server.key -out demo-server.csr \
  -subj "/CN=demo.lab.local"
```

## 3. Sign the CSR with SAN extension
Create a file named server-ext.cnf:
```ini
subjectAltName = DNS:demo.lab.local,IP:127.0.0.1
extendedKeyUsage = serverAuth
keyUsage = digitalSignature,keyEncipherment
```

```bash
openssl x509 -req -in demo-server.csr -CA lab-ca.crt -CAkey lab-ca.key \
  -CAcreateserial -out demo-server.crt -days 30 -sha256 \
  -extfile server-ext.cnf
```

## 4. Inspect and verify
```bash
openssl x509 -in demo-server.crt -noout -subject -issuer -dates -ext subjectAltName
openssl verify -CAfile lab-ca.crt demo-server.crt
```

## Concepts to explain
- Private key: secret cryptographic material; never share.
- CSR: request containing a public key and requested identity.
- CA: trusted signer.
- Certificate: binds a public key to an identity.
- SAN: DNS names/IP addresses accepted for server identity.
- EKU: intended certificate usage, such as serverAuth or clientAuth.

## Exercise
Create a second certificate with a different SAN. Verify it with the lab CA, then verify that a hostname absent from the SAN should not be trusted by a correctly configured TLS client.

Delete the lab private keys securely when finished. This exercise does not replace Kubernetes certificate-management procedures.
