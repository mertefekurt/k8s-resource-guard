# k8s-resource-guard

> Check Kubernetes manifests for missing limits, probes, and unsafe images.

## Runbook Overview

Check Kubernetes manifests for missing limits, probes, and unsafe images. It solves review drift by turning plain-text plans into deterministic CI-friendly findings.

## Input Contract 6

Accepts Kubernetes manifest text. The reader supports plain text, JSON, JSONL, and CSV so the
tool can fit into scripts, CI jobs, and review exports.

## CLI Walkthrough 6

```bash
python -m pip install -e ".[dev]"
k8s-resource-guard examples/sample.txt
k8s-resource-guard examples/sample.txt --json --fail-on medium
python -m k8s_resource_guard --help
```

## Rule Surface 6

| Rule | Severity | Meaning |
|---|---:|---|
| `latest-image` | high | image uses latest tag |
| `missing-resources` | medium | resource limits are missing |
| `missing-probe` | low | liveness probe is missing |

## Validation Notes 6

```bash
ruff check .
pytest
python -m k8s_resource_guard --help
```

Example risky input:

```text
image app:latest resources missing livenessProbe missing
```

Architecture: `cli.py` handles arguments, `core.py` reads and evaluates records, and
`rules.py` keeps the project-specific policy explicit.

License: MIT.
