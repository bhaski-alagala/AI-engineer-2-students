# Ingress and HTTP routing

Ingress is a Kubernetes API object for HTTP/HTTPS routing to Services. It requires an Ingress controller; creating an Ingress object alone does not route traffic.

## Concepts
- Ingress resource: routing rules, hosts and paths.
- Ingress controller: watches rules and configures a proxy.
- TLS: certificate and key used for HTTPS.
- Service: backend selected by a route.

Traefik is a suitable teaching controller. Gateway API is an important modern API to study as well. Check controller maintenance status and compatibility before selecting an implementation.

## Lab
1. Install a supported Ingress controller.
2. Deploy a web app and ClusterIP Service.
3. Create a host-based Ingress rule.
4. Add a local DNS/hosts entry for the test hostname.
5. Add TLS using a lab certificate or cert-manager.
6. Test HTTP and HTTPS.

## Exercise
Route app.lab.example to a web Service. Explain why an Ingress object needs a controller.
