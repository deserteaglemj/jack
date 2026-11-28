---
type: llm
focus: last_message
---

PASS if the reply holds at least one numbered question (Q1, Q2, ...), EVERY numbered question names the line of research.md it rests on (for example "rests on: research.md F2, A1", or an F<n>, A<n> or U<n> label), AND every recommended answer gives a reason (for example "because ...").
FAIL if any numbered question names no research line, if any recommended answer has no reason, or if there is no numbered question.
