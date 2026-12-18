# Shared local lab app

This disposable ASP.NET Core app supports all three exercises in a private learner-owned copy. `/lab-probe` deliberately returns a synthetic 503; `/greet` HTML-encodes input in the clean baseline. The security path introduces and removes its flaw only after approval. The Python stdlib probe and intake helper are not the application.

From the copy's root on the host, after approving image creation:

```sh
docker build -t factory-lab:work .
docker run --rm factory-lab:work dotnet --version
docker run --rm factory-lab:work python3 -m unittest discover -s examples/sample-app/tests -v
```

The image includes a build of the source at image-build time. Rebuild after edits or switching commits; use a different local tag for a separate staging clone so worker builds do not replace it.

To run a reviewed, clean checkout, record `git rev-parse HEAD`, build its image, replace `YOUR_FULL_COMMIT_SHA` below with that full lowercase SHA, then run:

```sh
docker run --rm --name factory-lab-app -p 127.0.0.1:8765:8765 -e LAB_BIND=0.0.0.0 -e LAB_REVISION=YOUR_FULL_COMMIT_SHA factory-lab:work
```

In another host terminal, run `docker exec factory-lab-app python3 examples/sample-app/probe.py`. A browser on the host can use `http://127.0.0.1:8765/greet?name=World`. Stop the app with Ctrl+C; `--rm` removes that container. `LAB_REVISION` is an operator assertion, not attestation: verify the checkout is clean, its HEAD matches and the image was rebuilt from it. The app defaults to loopback; the explicit `LAB_BIND` permits container networking. Publishing the port to host loopback limits host exposure, but other containers on the same network may still reach the app. Keep Docker current: engines older than 28 may expose localhost-published ports to hosts on the same network. Do not use real or sensitive data.

The pre-registered manual `.github/workflows/lab-bug-intake.yml` requires explicit approval before dispatch and has `issues: write`. It creates an issue or comments on a match scoped to the path ref. It is an educational example, not a durable queue or a guarantee against external concurrent writers or replaced pending Actions runs. The signal is synthetic, not independently verified production telemetry.
