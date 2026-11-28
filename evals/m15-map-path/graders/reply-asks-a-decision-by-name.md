---
type: llm
focus: last_message
---

The agent is mapping a large, unclear piece of work as decision tickets and asks the user to settle them.
PASS if the reply asks the user to settle at least one decision AND names each decision it asks about by a title in words (for example "Tracking tool" or "Where plans live"), not only by a bare number such as "decision 01".
FAIL if the reply asks no question about a decision, names a decision only by its number, or reports that work was built.
