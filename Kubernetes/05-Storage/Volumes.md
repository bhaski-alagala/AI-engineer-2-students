# Volumes

A Volume makes storage available to containers in a Pod. Some volumes are temporary; others connect to storage managed outside the Pod.

Common examples:
- emptyDir: temporary scratch space for the lifetime of a Pod.
- configMap and secret: expose configuration data.
- persistentVolumeClaim: mount storage managed through a claim.

## emptyDir example
```yaml
volumes:
  - name: scratch
    emptyDir: {}
containers:
  - name: app
    image: busybox:1.36
    command: ["sh", "-c", "echo hello > /scratch/message; sleep 3600"]
    volumeMounts:
      - name: scratch
        mountPath: /scratch
```

## Exercise
Write a file to emptyDir, delete the Pod and explain why this is not durable application storage.
