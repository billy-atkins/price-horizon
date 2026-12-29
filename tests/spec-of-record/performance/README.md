# Audit performance benchmarks

Use the screen to measure elapsed time and work. Its assertions reject measurements when the workload changes. They establish no functional coverage. The independent pytest cases under `tests/spec-of-record/scripts/` establish script behavior under [Script Tests](../../../specs/methodology/skills/authoring-a-skill.md#script-tests).

The full screen needs Git, the installed search model and the dependencies for the audit tests. It creates temporary projects with local Git repositories and launches no readers. Choose a new label for each run. Run these commands from the project root with the project Python runtime.

```text
python -B tests/spec-of-record/performance/screen.py trial
python -B tests/spec-of-record/performance/screen.py quick --prepass
python -B tests/spec-of-record/performance/reader_delivery.py PROJECT ASSIGNMENT.json
```

Run the delivery benchmark separately against a saved assignment with its original project. It starts one checked process per share and requests each numbered piece in order. The benchmark compares the complete output with the saved pieces and prints elapsed seconds by share. This measures retrieval, including process startup. It launches no agents and submits no answers.

Run `screen.py trial` for the complete workload. Add `--prepass` for the pre-pass alone. The screen uses one 75-second budget across its workers. Each worker starts in a fresh interpreter. The launcher saves timings, counts, input fingerprints and per-worker logs under `.ai/tmp/audit-performance/<label>/`. Read `screen.md` for a summary and `results.json` for details. If a worker fails or exceeds the budget, its log identifies the last operation or group reached. No passing report is written.

## Reading the screen

The `context` measurements time a single changed definition in a 256-function module and repeated citations with identical headings in a 2,000-line file. Each measurement uses the median of three samples. Check the retained line counts, change addresses and citation key size alongside elapsed time. These are preparation costs. Reader judgments, extra source opened and model usage require a separate reader trial.

The screen fails on a changed scenario inventory, changed expected work or coverage, or extra work above a recorded limit. A timing increase over both 25% and 5 ms is marked for investigation. Repeat those cases under comparable conditions. An elapsed time varies with the machine and its other work.

The citation and rule workloads run in separate fresh processes. Each must load the Logic Constructs table once for its Markdown files and build zero inventories of specification texts. The screen saves both counts in the measurement details. These controls catch repeated canon reads even when machine load obscures their cost.

The report measurements isolate the script checks that a report includes. Their reference times are medians of three runs with the previous readers. All use the same 128-station project, compare the full set of findings and warnings by digest, and require one Git ignore check. Project creation, saving the pre-pass evidence and starting Python are outside the timed intervals.

| Measurement | Starting State | Full File Checks |
|---|---|---:|
| report.cold-checks | Fresh process without saved evidence | 1 |
| report.saved-checks | Verified evidence with the canon already in memory | 0 |
| report.reopened-checks | Verified evidence in a new process, as when joining from a separate command | 0 |

Use `bench.join` to see the cost of taking in answers and producing the whole report. The separate `report.render-and-reconcile` measurement repeats report writing after that scenario's answers have been joined.

The audit references preserve the development screen's synthetic controls for audit selection, distribution, repair, retries, grouping, discovery, joining and other script operations. They use first samples, except for follow-up discovery which uses medians of three. The release measurements use the median of three runs on a separate six-file project. They check Standard, architecture, index descriptions and both additions together. The pre-pass references are medians of three with the optimization enabled. The control table shows the corresponding measurements with one optimization disabled at a time. These include the overhead of counting operations.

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

## Temporary comparison of reading assignments

Run `python -B tests/spec-of-record/performance/reading_comparison.py` with the project Python runtime to print the two assignment inputs as JSON. The helper reads [Classification of Reading Checks](../../../specs/methodology/semantic-check-methods/reading-units.md#classification-of-reading-checks). Only rows with Enabled set to `true` enter either input. The inventory includes the separate architecture and index descriptions readings. Apply the same depth and additions to both inputs. Its fingerprint pins the questions, citations, prerequisites, targets, evidence and audit names. Compare runs only when their workload fingerprints agree. Family assignments may vary. The same checks appear once by method and once by evidence group and family.

This compares rule assignment for a common workload. The Git packager assigns entire methods. A timing comparison with Git also needs identical targets, applicable obligations, discovery results and evidence. Do not credit disabled rows or pass the full inventory to readers. Keep the inventory outside the timed target snapshot unless both runs audit the identical copy. This experiment runs separately from the performance screen and awards no audit coverage.

Before opening a pull request, remove the temporary column, its comparison instructions, this helper and this section. Retain the inventory and its family assignments.

## Construct reading regression

This separate trial compares two deliveries of the same synthetic judgments. It uses the ordinary delivery function with the whole method as a control and with the current reading table for the other run. Both use the same revision of the canon. The single-case check gets the same passage in both. The trial measures coverage by the reader even where a mechanical check could also detect a defect. It does not award audit credit.

Prepare both packages with the project runtime from the project root. Give each trial a fresh label of the same length. The output is under `.ai/tmp/construct-benchmark/<label>/`.

```text
python -B tests/spec-of-record/performance/construct_readings.py alder --whole-method
python -B tests/spec-of-record/performance/construct_readings.py hazel
```

Compare the workload key and targets in both metrics files before dispatch. Record the estimate, first delivery time and median of five warm deliveries. These timings exclude setup and readers. For elapsed reader time, record dispatch and the final answer write separately for each run. Reverse launch order on a repeat.

Give each package to a fresh reader with the same model and effort. Keep the source, metrics, reviews and other answers out of its context. Have it read the entry files, its `share.md` and every piece in order. To print a piece with the runtime, use `python -B tests/spec-of-record/performance/construct_readings.py alder --piece 1` with that reader's label and piece number.

Ask the reader to treat each example as a separate spec. Judge only the named question. Include both selection and correctness for constructs. Apply only the single-case rule for sentence judgments. Return `answers.json` in that trial's folder, a JSON object keyed by every assigned J ID. Each value is a list of distinct defects with one reason per defect, or an empty list when satisfied. Treat an incomplete reading as an invalid run.

After the answers arrive, independently match each reason to the corresponding issue slug in `CASES`. Write `review.json` using the same IDs, lists and order. Use `extra` for an unmatched reason. Check the cited passages before attributing an extra flag to the reader. If the fixture itself has an unintended defect, keep the evidence, fix the fixture and rerun both arms. The scorer checks the saved workload and scores each issue separately. A missed issue or extra flag fails the run.

```text
python -B tests/spec-of-record/performance/construct_readings.py alder --score
python -B tests/spec-of-record/performance/construct_readings.py hazel --score
```
