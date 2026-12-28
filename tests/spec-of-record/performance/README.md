# Audit performance benchmarks

Use the screen to measure elapsed time and work. Its assertions reject measurements when the workload changes. They establish no functional coverage. The independent pytest cases under `tests/spec-of-record/scripts/` establish script behavior under [Script Tests](../../../specs/methodology/skills/authoring-a-skill.md#script-tests).

Run the following commands from the project root with the project Python runtime. Use a new label for each run. The full screen needs Git, the installed search model and the same dependencies as the audit tests. It creates temporary projects, including small local Git repositories. It launches no readers.

```text
python -B tests/spec-of-record/performance/screen.py trial
python -B tests/spec-of-record/performance/screen.py quick --prepass
```

Run `screen.py trial` for the complete workload. Add `--prepass` for the pre-pass alone. The screen uses one 75-second budget across its workers. Each worker starts in a fresh interpreter. The launcher saves timings, counts, input fingerprints and per-worker logs under `.ai/tmp/audit-performance/<label>/`. Read `screen.md` for a summary and `results.json` for details. If a worker fails or exceeds the budget, its log identifies the last operation or group reached. No passing report is written.

## Reading the screen

The screen fails on a changed scenario inventory, changed expected work or coverage, or extra work above a recorded limit. A timing increase over both 25% and 5 ms is marked for investigation. Repeat those cases under comparable conditions. An elapsed time varies with the machine and its other work.

The audit references preserve the development screen's synthetic controls for audit selection, distribution, repair, retries, grouping, discovery, joining and other script operations. They use first samples, except for follow-up discovery which uses medians of three. The pre-pass references are medians of three with the optimization enabled. The control table shows the corresponding measurements with one optimization disabled at a time. These include the overhead of counting operations.

| Measurement | Workload | Required Result |
|---|---|---|
| targets | 500 indexed heading references | No target rereads |
| selectors | 250 copies of one valid selector and two invalid references | Three validations and two separate diagnostics |
| projections | 288 different document bodies | One reading of headings and one of live text per body |
| declarations | 2,000 requests for one decision table | One parse and four rows on each request |
| membership | 80 additional application files and a document using a recorded abbreviation | No linear scan of application paths and one diagnostic |

The ordinary audit tests in `test_prepass_work.py` and `test_audit_run.py` check these operations independently of elapsed time. Keep the stored baseline under review when changing the workloads. Compare equivalent inputs and findings before revising a reference. The runner never rewrites `baseline.json`.

## Timing a complete fresh pre-pass

```text
python -B tests/spec-of-record/performance/fresh.py guides documents
python -B tests/spec-of-record/performance/fresh.py scripts citations
python -B tests/spec-of-record/performance/fresh.py project checkout
```

These are separate runs, each with a 75-second budget. `documents` exercises 121 synthetic documents. `citations` exercises 100 annotated scripts. `checkout` measures the current checkout. The receipt goes to a temporary directory. Timing starts at the pre-pass call and ends after it writes its receipt. This excludes reader work, packaging, joining and interpreter startup.

Append `--before PATH` to compare another checkout containing the same installed canon and a compatible pre-pass. Both builds run against the same project in separate Python processes and share the time limit. The comparison checks the file bytes, paths, tracked membership, findings and warnings before reporting a change. Repeat with fresh labels for a distribution of timings.
