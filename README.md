<p align="center">
  <img src="assets/readme-cover.svg" alt="K8s Resource Guard cover" width="100%" />
</p>

# K8s Resource Guard

![stack](https://img.shields.io/badge/stack-Python-2563eb?style=flat-square) ![python](https://img.shields.io/badge/python-3.11-16a34a?style=flat-square) ![license](https://img.shields.io/badge/license-MIT-dc2626?style=flat-square) ![ci](https://img.shields.io/badge/ci-GitHub%20Actions-7c3aed?style=flat-square)

Check Kubernetes manifests for missing limits, probes, and unsafe images.

## Why it exists

Small review tasks are easy to skip when the signal lives in notes, spreadsheets, or loosely formatted exports. `k8s-resource-guard` turns those checks into a repeatable command with plain findings and CI-friendly exit codes.

## Quick run

```bash
python -m pip install -e ".[dev]"
k8s-resource-guard examples/sample.txt
k8s-resource-guard examples/sample.txt --json --fail-on medium
```

## Rule set

| Rule | Severity | What it catches |
| --- | --- | --- |
| `latest-image` | high | image uses latest tag |
| `missing-resources` | medium | resource limits are missing |
| `missing-probe` | low | liveness probe is missing |

## Input

The reader accepts plain text, JSON, JSONL, and CSV. That keeps it useful for hand-written notes, review exports, and small automation jobs.

## Sample risky input

```text
image app:latest resources missing livenessProbe missing
```

## Development

```bash
python -m pip install -e ".[dev]"
ruff check .
pytest
python -m k8s_resource_guard --help
```

`cli.py` handles arguments, `core.py` reads and evaluates records, and `rules.py` keeps the K8s Resource Guard policy easy to review.
