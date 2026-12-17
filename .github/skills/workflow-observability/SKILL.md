---
name: workflow-observability
description: walk fdes through github actions and gh-aw execution observability using logs, timing, failure classification, cost and review signals, and optional opentelemetry or azure monitor integration. use for workflow monitoring, tracing, metrics, telemetry, or bot bottleneck analysis.
---

# Workflow observability

1. Read [exercise.md](exercise.md) and `references/observability-landscape.md`. Ask for a **sandbox-only** Actions run ID or safe sample; do not require successful previous labs. Confirm logs are safe to inspect and redact private fields.
2. Teach evidence hierarchy: workflow/job/step logs and timings first → human queue time and retries → optional OTLP correlation. Do not claim Azure traces from ordinary Actions logs.
3. Have learner sketch an event timeline, identify one bottleneck/failure, propose a discriminating metric, and verify its data origin. Distinguish estimated from observed execution cost, inference consumption, and human wait time.
4. OTLP/Azure is optional and approval-gated. Check actual gh-aw `observability.otlp` frontmatter, collector endpoint, encoding, auth, ingestion and cost; **never** paste credentials, deploy collector, or enable data export automatically.
5. Require observed run IDs, status, timestamp units and calculation method. If no run, use a **clearly synthetic** trace sample and status `walkthrough-only`.
