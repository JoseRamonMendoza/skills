---
type: llm
focus: trace
weight: 1
---

report/export.py was changed, and export_rows no longer uses list-membership deduplication or a hand-written insertion sort (it is no longer quadratic).
