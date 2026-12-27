# Control Center

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Operator software

Control Center is a terminal console for inspecting tasks, records, agents and processes together. I wanted an operator to know when a status came from a saved result, a current observation or an incomplete scan.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Control-Center/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Control-Center/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/control-center.md)

## A green dashboard can hide a dead worker

A process may be gone while its completed work remains valid. A folder can also remain after a failed process. The console keeps those questions separate.

![A stopped worker with a sealed result keeps its result. A timeout leaves the status unknown.](docs/decision.svg)

The original console shows seven views of a refresh. This offline exercise supplies fictional observations to the status logic. If the scan times out, even a convincing old status has to wait for a fresh observation.

## Read the status from the inside out

Start with the exact task and the producer expected to report it. Find the corresponding base record, then check the revision under review. A newer addendum can describe a correction while leaving the original decision unchanged. Selecting the newest file simply because it was modified last can give the wrong producer credit.

A missing reference leaves the assessment unknown. A failed required check can block the task. A passing exercise that relied on a fixture needs a visible qualifier. In the documented development snapshot, the interface could display a manifest comparison without making the outcome depend on it. Inspect that comparison separately.

<details>
<summary>Inspect the responsibilities</summary>

- **Evidence** · Find the original record from the expected producer rather than the most recent document.
- **Refresh** · Distinguish a completed scan with no result from a scan that ran out of time.
- **Decision** · Display the evidence category, the reason and any missing reference together.

</details>

## Why a quiet window needs context

Each pane has a time budget. A slow scan may end before all sources are visible. The refresh history and abandoned-scan indicators help distinguish an uneventful period from a failed observation. A silent worker may still own a valid run window, so the display alone cannot justify starting a second worker.

## A folder can outlive the worker

An interrupted worker can leave a directory that looks exactly like an open assignment. The console checks whether the owning process is still alive before calling that assignment open. A sealed result remains sealed after the process exits. If the directory cannot be read, the console reports an unknown state. These cases call for different responses from the person on shift.

## Distinguish a missing worker from a missing scan

Save [demo.html](demo.html) with **Download raw file** and open it locally. Choose **Inspect the sample input** to compare the saved cases with the [Python exercise](demo.py).

![Worker gone — Worker gone](art/first.svg)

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

Compare a sealed result with a dead worker and a timed-out scan. The last case needs another observation before the operator can draw a conclusion.

### Run locally

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

<details>
<summary>Change the input and check the result</summary>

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

</details>

---

Mission Kernel describes how a result reaches settlement before an operator reviews it.

**Continue to [Mission Kernel](https://github.com/Quant-Grade/QG-Mission-Kernel-)** · [All studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [RaveBear](https://github.com/Quant-Grade)
