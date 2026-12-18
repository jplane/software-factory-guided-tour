# Validation and readiness

The bundled ASP.NET Core app, Python stdlib probe/intake tests, manual workflows and side-by-side SDK container are learning assets, not production infrastructure. The .NET 8 baseline is unsupported and must remain disposable.

## Local checks

Use the [sample commands](examples/sample-app/README.md) to build the local image and run its tests. The catalog check is `python3 scripts/validate_package.py` where Python is available; CI also runs it.

The package checker validates required files, routes, metadata and local Markdown links and rejects `.env` files. In `--package` mode it also rejects Git metadata and unexpected generated workflow locks, while allowing only the bundled `lab-agent.lock.yml`. These are structural checks, not proof of security, permissions or GitHub semantics.

The locally built image was exercised with Docker on Linux x64 with SDKs 8.0.428 and 10.0.405 and both ASP.NET Core runtimes. Images for both targets built, passed tests and served the host through a loopback-published port; the .NET 10 startup log identified its runtime. In temporary copies the documented bug regression failed then passed after correction, and the controlled HTML-encoding regression failed after injection and passed after restoration. A synthetic `.env` and unrelated text file were excluded from the build context. These local simulations do not establish GitHub or scanner behavior. The official image manifests include Linux x64 and arm64, but Podman, native Windows x64 and Apple Silicon Macs have not been verified. A non-root SDK may print a first-run workload-verification warning; no optional workloads are required by the app. Do not run `dotnet workload update` merely to silence it.

The agentic source was compiled locally, not executed. Live GitHub intake, PR checks/rules on path bases, CodeQL branch finding and rescan, Autofix, agent inference, supported-client coaching and full learner-operated release loops remain unverified. A genuine scan or agent run requires applicable access, permissions, configuration and explicit approval. Record missing results as partial or walkthrough-only, not passes. Store evidence privately outside the repository and sanitize it before sharing.
