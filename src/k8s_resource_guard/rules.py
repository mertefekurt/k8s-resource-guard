from __future__ import annotations

from k8s_resource_guard.models import Rule

PROJECT_NAME = 'k8s-resource-guard'
SUMMARY = 'Check Kubernetes manifests for missing limits, probes, and unsafe images.'
SAMPLE_RISK = 'image app:latest resources missing livenessProbe missing'
SAMPLE_CLEAN = 'image app:1.2.0 resources limits set livenessProbe configured'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "service", "endpoint", "field", "event")

RULES = (
    Rule(
        code='latest-image',
        severity='high',
        pattern='image\\s+\\S+:latest',
        message='image uses latest tag',
        recommendation='pin image tag or digest',
    ),
    Rule(
        code='missing-resources',
        severity='medium',
        pattern='resources\\s+(missing|none|null)',
        message='resource limits are missing',
        recommendation='set CPU and memory requests and limits',
    ),
    Rule(
        code='missing-probe',
        severity='low',
        pattern='livenessProbe\\s+(missing|none|null)',
        message='liveness probe is missing',
        recommendation='add liveness and readiness probes',
    ),
)
