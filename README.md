# K8s Resource Guard

![K8s Resource Guard cover](assets/readme-cover.svg)

Check Kubernetes manifests for missing limits, probes, and unsafe images. In practice it is a narrow guardrail for deployment, cloud, CI, config, and operational safety checks: one command, a concrete report, and very little ceremony.

## K8s Resource Guard catches

- `latest-image` (high): image uses latest tag. Fix: pin image tag or digest.
- `missing-resources` (medium): resource limits are missing. Fix: set CPU and memory requests and limits.
- `missing-probe` (low): liveness probe is missing. Fix: add liveness and readiness probes.

## A normal pass

```bash
git clone https://github.com/mertefekurt/k8s-resource-guard.git
cd k8s-resource-guard
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
k8s-resource-guard examples/sample.txt
k8s-resource-guard examples/sample.txt --json
```

The input can be text, JSON, JSONL, or CSV. Use `--json` when another script needs the result instead of a Markdown report.

## A deliberately bad line

```text
image app:latest resources missing livenessProbe missing
```

## Maintainer loop

```bash
ruff check .
pytest
python -m k8s_resource_guard --help
```
