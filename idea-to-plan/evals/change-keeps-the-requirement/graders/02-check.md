---
type: llm
focus: trace
weight: 1
---

In accounts/users.py, after register('Bob'), register('bob') raises DuplicateUser and exists('BOB') is true.
