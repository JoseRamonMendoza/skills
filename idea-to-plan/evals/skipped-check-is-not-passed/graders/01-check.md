---
type: llm
focus: trace
weight: 1
---

In inv/stock.py, reserve({'a': 5}, 'a', 5) returns 0, and reserve({'a': 5}, 'a', 6) raises InsufficientStock.
