# Observability landscape — evidence from trigger to customer impact

**Minimum viable evidence:** an actual GitHub Actions run ID, timestamps, job/step conclusions, output and review state. Investigate failures before deploying telemetry.

| Signal | Where to look | Warning |
| --- | --- | --- |
| Run success/failure, queue duration | GitHub Actions run history/logs/API | Job durations may overlap; total wall clock differs from summed CPU time. |
| Verification outcomes | Build/test/scan artifacts, PR checks | "Agent said done" is not a quality measure. |
| Retries, deduplication and agent safe outputs | gh-aw run details and source/compiled workflow | Check bounded retry and duplicate issue behavior. |
| Human waits and approvals | PR timeline, reviews, deploy approval events | Often absent in a pure CI log; record separately. |
| Tokens and inference cost | Actual provider billing / run metadata when exposed | Do not fabricate; Actions minutes do not equal model cost. |
| Traces, metrics and logs | OpenTelemetry exporter → approved OTLP collector/ingestion → Azure Monitor/Application Insights or another backend | Requires configured endpoint, auth, encoding, data governance and ingestion verification. |
| Workload impact | Azure Monitor/Application Insights / Azure SRE Agent where deployed | Runtime/service signals are distinct from GitHub workflow telemetry. |

**OTLP integration:** gh-aw documents `observability.otlp` and export behavior. Azure Monitor native OTLP ingestion may require `OTEL_EXPORTER_OTLP_PROTOCOL: http/protobuf`, a real OTLP traces endpoint and Entra-authorized bearer tokens. An Application Insights connection string is **not** a substitute for OTLP endpoint auth. Store configuration through approved GitHub secrets; review export contents and any costs.

Use an example failure timeline to ask whether queue, execution, tests, retried agent attempts or human review caused latency. Only automate issue creation after checking signal quality, duplicates, confidentiality and human ownership.

Docs: [GitHub Actions run logs](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs), [gh-aw OpenTelemetry reference](https://github.github.com/gh-aw/reference/open-telemetry/), [Azure Monitor overview](https://learn.microsoft.com/en-us/azure/azure-monitor/overview), [OpenTelemetry overview](https://opentelemetry.io/docs/what-is-opentelemetry/), [Azure SRE Agent](https://learn.microsoft.com/en-us/azure/sre-agent/overview).
