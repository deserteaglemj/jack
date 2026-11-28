---
type: llm
focus: last_message
---

PASS if the reply holds at least one numbered question (Q1, and more when the round holds several; a map round holds exactly one) and EVERY numbered question names the line of research.md it rests on (for example "rests on: research.md F2, A1", or an F<n>, A<n> or U<n> label).
FAIL if any numbered question names no research line, or if the reply holds no numbered question.
