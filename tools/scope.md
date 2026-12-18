# Turn example workflows into testable draft client scopes

Run `python tools/scope.py < brief.json`. This illustrates a quote in cents, not a published rate.

```json
{"kind":"csv-cleanup","units":3,"minutes":20,"sessions":4,"setup":90,"price":5000}
```

For csv-cleanup the units are source files. For api-to-csv use pages. Enter measured manual minutes per run, runs per period and estimated one-time delivery minutes. Agree on currency and period with the client. The generated scope lists the acceptance check, the deliverables and the next question. Record exclusions, change requests, maintenance and approval separately.

Use synthetic examples to demonstrate a rejected supplier row or a failed page. Verify the reconciliation report with the client. Record real time saved only after measuring the new workflow. No data leaves this tool.

Run `cd tools && python -m unittest test_scope`.
