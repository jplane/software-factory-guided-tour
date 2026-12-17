# Exercise — workflow observability

**Estimated:** 60 min. **Prerequisites:** GitHub Actions run in a disposable sandbox with `gh auth`; optional gh-aw run and Azure Monitor/OpenTelemetry account with approved ingestion.

## 1. Choose a run

- Ask learner for a safe sandbox run, preferably the first agentic automation or sample CI. Use `gh run list --limit 10` and `gh run view <run-id>` for run metadata; `gh run view <run-id> --log` for logs only if content is approved for sharing. Record run URL/ID, trigger, branch, conclusion, started/completed times, jobs/steps and any human approvals.
- If no GitHub access, use the **synthetic** data below only for an offline timing exercise and label the note `simulated`.

## 2. Build a short timeline

- Classify at least four stages: trigger/queue, setup, active execution (test or agent), and review/output. Capture UTC timestamps and calculate durations using end-minus-start; do not infer missing start/end or conflate parallel job times with elapsed wall-clock.
- Synthetic sample (not a real run): trigger `12:00:00Z`, job start `12:00:30Z`, setup done `12:01:10Z`, execution done `12:03:10Z`, output review done `12:08:10Z`. Thus queue=30s, setup=40s, execution=120s, review wait=300s, total=490s. Ask learner which stage is the limiting factor and which is not visible from logs alone.
- For a failing run: name the first failing step and error category (permission, test, agent/tool, API rate limit, policy, missing resource), distinguish upstream cause from downstream failure, record manual retries.
- If the selected run is a GitHub Agentic Workflow, inspect its source and compiled lock alongside the run. Identify the trigger, inference and safe-output stages where visible, then check the report against its inputs; mark missing timings or output `not captured`. Compare these observations with a conventional Actions test run if one is available. The [first agentic automation exercise](../first-agentic-automation/exercise.md) can provide a sandbox run, but is not a prerequisite.

## 3. Define measurements and limits

- Create a 5-column note: metric, source (Actions logs / gh-aw output / reviewer timestamp / Azure traces), unit, observed value or `not captured`, and desired alert threshold. Include **success rate**, queue/wait time, retries, run duration, and output verification status. Add billed model tokens/cost only if the provider exposes an authoritative value; otherwise mark `unknown`.
- Ask: "What would trigger a GitHub issue, and what should require a human?" Keep alert creation proposal-only unless separately approved.

## 4. Optional: OTLP/ Azure Monitor

- Read the [gh-aw OpenTelemetry reference](https://github.github.com/gh-aw/reference/open-telemetry/) and [Azure Monitor overview](https://learn.microsoft.com/en-us/azure/azure-monitor/overview). Confirm target ingestion route, data sensitivity, costs, region and operator approvals. For gh-aw, check `observability.otlp` as supported by installed version, required protocol (Azure often HTTP/protobuf), endpoint and authorization. A connection string alone is not an OTLP endpoint.
- Only if explicitly approved, configure in **sandbox** using a team-approved collector/endpoint, store credentials in GitHub secrets, compile a changed workflow as needed, execute one test and **verify exported spans appear in the intended backend**. If ingestion fails, document config/run error without claiming a connected trace.
- Do not export model prompts, customer data, unredacted log bodies or secrets to a telemetry sink. No collector provisioning/deployment in this lab.

**Verified done:** real run timeline with timestamps, bottleneck/failure interpretation, source/metric note, and one suggested control point. OTLP verification is optional and only complete when backend ingestion is observed. **Fallback:** synthetic timeline + design = `walkthrough-only`, not real observability.
