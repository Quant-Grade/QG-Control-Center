# Control Center

**[Quant-Grade](https://github.com/Quant-Grade) / RaveBear**   ·   Operational command console

The directory for a worker still exists, the last heartbeat looks fresh, and the process is gone. A green light here could leave a shift waiting on nobody.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Control-Center/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Control-Center/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/control-center.md)

![Worker gone — Worker gone](art/first.svg)

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 7 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

Switch between a closed worker and a sealed result. The result can outlive the process. A rehearsal, an unreadable folder and a timed-out scan carry different levels of evidence.

![Sealed result — Sealed result](art/compare.svg)

| Scenario | Expected result |
| --- | --- |
| Worker gone | Worker gone |
| Sealed result | Sealed result |
| Rehearsal | Rehearsal |
| Timeout | Unknown |
| Unreadable | Unknown |
| Running | Working |
| Old heartbeat | Refresh required |

The console reads fictional observations only. It never scans processes, host settings or a filesystem.

## Run it with your own inputs

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

For a custom run, copy the following input into `trial.json`, change one value and run `python demo.py --input trial.json`. Keep the same field names and types.

```json
{
  "source": "live",
  "scan_complete": true,
  "readable": true,
  "alive": false,
  "sealed": false,
  "age": 8
}
```

[The tests](test_demo.py) check the expected outcomes in [cases.json](cases.json), repeat each evaluation and verify that the input stayed intact. The offline view contains the original examples and does not read your custom file.

---

**Inside the wider project** · The following design notes cover the source project. Any historical results refer to those earlier builds.

## What the operator sees when evidence is missing

RaveBear Control Center is a terminal console for checking work across agents, tasks, saved records and running processes. Its seven panes display different slices of the same refresh. An operator can inspect the evidence behind a result before deciding whether a task warrants intervention.

## Read the status from the inside out

Start with the exact task and the producer expected to report it. Find the corresponding base record, then check the revision under review. A newer addendum can describe a correction while leaving the original decision unchanged. Selecting the newest file simply because it was modified last can give the wrong producer credit.

A missing reference leaves the assessment unknown. A failed required check can block the task. A passing exercise that relied on a fixture needs a visible qualifier. In the documented development snapshot, the interface could display a manifest comparison without making the outcome depend on it. Inspect that comparison separately.

| Component | What to check |
| --- | --- |
| **Evidence** | Find the original record from the expected producer rather than the most recent document. |
| **Refresh** | Distinguish a completed scan with no result from a scan that ran out of time. |
| **Decision** | Display the evidence category, the reason and any missing reference together. |

## Why a quiet window needs context

Each pane has a time budget. A slow scan may end before all sources are visible. The refresh history and abandoned-scan indicators help distinguish an uneventful period from a failed observation. A silent worker may still own a valid run window, so the display alone cannot justify starting a second worker.

## A folder can outlive the worker

An interrupted worker can leave a directory that looks exactly like an open assignment. The console checks whether the owning process is still alive before calling that assignment open. A sealed result remains sealed after the process exits. If the directory cannot be read, the console reports an unknown state. These cases call for different responses from the person on shift.
