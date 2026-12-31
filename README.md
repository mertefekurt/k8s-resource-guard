# k8s-resource-guard

This project is now part of [recordlint](https://github.com/mertefekurt/recordlint) as `recordlint check k8s-resource-guard`. This repository is archived.

Check Kubernetes manifests for missing limits, probes, and unsafe images.

It is a small command-line checker with no dependencies. Give it a file of short, plain-language records and it reports the ones that match a known problem.

## Checks

| Rule | Severity | Problem | Suggested fix |
| --- | --- | --- | --- |
| `latest-image` | high | Image uses latest tag | Pin image tag or digest |
| `missing-resources` | medium | Resource limits are missing | Set CPU and memory requests and limits |
| `missing-probe` | low | Liveness probe is missing | Add liveness and readiness probes |

## Install

Requires Python 3.11 or newer.

```bash
git clone https://github.com/mertefekurt/k8s-resource-guard.git
cd k8s-resource-guard
python -m pip install .
```

## Example

`examples/sample.txt` contains:

```text
image app:latest resources missing livenessProbe missing
```

```bash
k8s-resource-guard examples/sample.txt
```

```text
# k8s-resource-guard report

risk level: **high**
score: `9`
records scanned: `1`

## Findings

- **high** `latest-image` in `line:1`: image uses latest tag
  - recommendation: pin image tag or digest
- **medium** `missing-resources` in `line:1`: resource limits are missing
  - recommendation: set CPU and memory requests and limits
- **low** `missing-probe` in `line:1`: liveness probe is missing
  - recommendation: add liveness and readiness probes
```

A record that passes every check looks like this:

```text
image app:1.2.0 resources limits set livenessProbe configured
```

## Options

- Input can be plain text (one record per line), CSV, JSON, or JSONL. The format is taken from the file extension; override it with `--format`.
- `--json` prints JSON instead of Markdown, and `--out FILE` writes the report to a file.
- `--fail-on low|medium|high` sets the lowest severity that fails the run (default: `high`).

Exit codes: `0` nothing at or above the threshold, `1` unreadable input, `2` findings at or above the threshold.

## Limitations

The rules are regular expressions over text ([rules.py](src/k8s_resource_guard/rules.py)). They recognise specific wording and do not parse real configuration or source files, so a clean report only means that none of these phrases appeared.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## License

[MIT](LICENSE)
