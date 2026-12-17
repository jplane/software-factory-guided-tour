# Sample app: tiny Python task labeler

A disposable, stdlib-only Python starter for the early labs. `tasklabels.py` normalizes labels and produces a short human-readable status. It intentionally leaves a **non-security** enhancement (`normalize_label` does not replace spaces with hyphens) for the issue-to-draft-PR exercise. It does **not** include credentials, cloud deployment, deliberately exploitable code, or running agent workflows.

From the learning catalog root:

```sh
python3 -m unittest discover -s examples/sample-app/tests -v
python3 examples/sample-app/tasklabels.py "My First Task" open
```

Create your **own sandbox GitHub repository** and copy the files from this directory (not the learning catalog custom agent config) into it. Ensure your chosen CI trigger matches the sample path and branch. To reproduce a failed gate, add a test expecting a behavior that has not yet been implemented; observe CI failure before implementing the fix. Do not weaken existing tests to make the gate pass.
