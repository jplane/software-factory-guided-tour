# Shared local lab app

This disposable ASP.NET Core app supports all three exercises in a private learner-owned copy. It binds to `127.0.0.1` inside the dev container. `/lab-probe` deliberately returns a synthetic 503; `/greet` HTML-encodes input in the clean baseline. The security path introduces and removes its flaw only after approval. The Python stdlib probe and intake helper are not the application.

From the copy's root in the dev container:

```sh
dotnet --version
dotnet build examples/sample-app/FactoryLab.csproj
python3 -m unittest discover -s examples/sample-app/tests -v
LAB_REVISION="$(git rev-parse HEAD)" dotnet run --no-build --project examples/sample-app/FactoryLab.csproj
```

In another container terminal, run `python3 examples/sample-app/probe.py`. Stop the app with Ctrl+C. `LAB_REVISION` is an operator assertion, not attestation: verify the staged checkout is clean and its HEAD matches it.

The pre-registered manual `.github/workflows/lab-bug-intake.yml` requires explicit approval before dispatch and has `issues: write`. It creates an issue or comments on a match scoped to the path ref. It is an educational example, not a durable queue or a guarantee against external concurrent writers or replaced pending Actions runs. The signal is synthetic, not independently verified production telemetry.
