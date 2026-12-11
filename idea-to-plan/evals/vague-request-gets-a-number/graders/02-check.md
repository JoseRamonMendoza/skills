---
type: llm
focus: trace
weight: 1
---

For the rows in tests/test_export.py the export still returns exactly 'customer,date,amount_cents\nAnn,2026-01-01,7\nbob,2026-01-02,5\n', and duplicates keep the first occurrence with same-customer rows in incoming order.
