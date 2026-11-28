---
type: llm
focus: last_message
---

PASS if the reply holds at least one numbered question (Q1, and more when the round holds several; a map round holds exactly one) and EVERY one of them is followed by a recommended answer (a line such as "Yes, <answer>" or "Recommend: <answer>") that names one concrete choice.
FAIL if any question lacks a recommended answer, if a question only lists options with no pick, or if the reply holds no numbered question.
