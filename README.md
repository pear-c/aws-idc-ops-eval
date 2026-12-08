# AWS and Data Center Operations Checks

I use AI in my work across AWS operations and data center infrastructure. This personal PoC illustrates one operational workflow with independently written code and a synthetic inventory.

The CLI applies the same backup and monitoring checks to AWS and data center assets. It reports stale backups, disabled monitoring, and missing observations as structured JSON. Missing observations appear as `unknown` so an operator can distinguish a coverage gap from a confirmed failure.

## Run locally

Python 3.9 or newer is sufficient.

```sh
python3 check.py inventory.json
python3 -B -m unittest
```

The bundled example returns three findings: a stale AWS backup, disabled monitoring on one data center asset, and an unknown backup status on another. The CLI reads a local JSON file and does not connect to infrastructure.

## Planned Grok evaluation

I plan to give Grok the JSON findings and ask it for a prioritized operator handoff that cites asset IDs, distinguishes confirmed issues from unknowns, and suggests what evidence to collect next. The CLI provides the findings used to check that summary. Model evaluation is a follow-up.
