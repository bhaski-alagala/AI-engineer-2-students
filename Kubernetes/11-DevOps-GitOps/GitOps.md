# GitOps

GitOps uses Git as the reviewed source of truth for desired application and cluster configuration. A controller reconciles the live cluster with declared state.

Good practices:
- Separate dev, test and production overlays/folders.
- Pin image tags or digests.
- Review changes through pull requests.
- Keep secrets out of plain text Git.
- Define who can approve and sync changes.

## Exercise
Create a repository folder with a Deployment and Service. Change replicas in Git and explain how a GitOps controller would apply the change.
