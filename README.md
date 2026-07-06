# K8s Resource Guard

| Detail | Value |
| --- | --- |
| Area | delivery |
| Entry | `k8s-resource-guard` |
| Input | plain text |
| Output | terminal findings, optional JSON |

![K8s Resource Guard cover](assets/readme-cover.svg)

## Use it when

This repository turns a tiny plain text into reviewable signals for Kubernetes delivery.

## Policy flow

![Workflow diagram](assets/readme-diagram.svg)

## Signals

- `latest-image` - image uses latest tag (high); pin image tag or digest.
- `missing-resources` - resource limits are missing (medium); set CPU and memory requests and limits.
- `missing-probe` - liveness probe is missing (low); add liveness and readiness probes.

## One-pass run

```bash
git clone https://github.com/mertefekurt/k8s-resource-guard.git
cd k8s-resource-guard
python -m pip install -e ".[dev]"
k8s-resource-guard examples/sample.txt
```
