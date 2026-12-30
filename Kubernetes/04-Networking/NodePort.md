# NodePort Service

NodePort exposes a Service on a port on each node's network interface. The default range is commonly 30000-32767.

```yaml
apiVersion: v1
kind: Service
metadata:
  name: web-nodeport
spec:
  type: NodePort
  selector:
    app: web
  ports:
    - port: 80
      targetPort: 80
      nodePort: 30080
```

Access from a trusted LAN client using a reachable node address, e.g. http://192.168.0.11:30080.

```bash
kubectl get svc web-nodeport
kubectl describe svc web-nodeport
```

NodePort is convenient for a lab, but not a complete production edge design. Restrict firewall access.

## Exercise
Deploy two replicas, expose NodePort 30080 and test from a second computer on the LAN.
