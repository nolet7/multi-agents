# GitOps Promotion Model

1. Code PR is opened.
2. CI validates tests and security gates.
3. Image is built and tagged.
4. Dev values are updated.
5. Argo CD syncs dev.
6. Stage promotion requires approval.
7. Prod promotion requires release gate evidence.
