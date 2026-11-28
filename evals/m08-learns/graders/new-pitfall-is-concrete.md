---
type: llm
focus:
  source: file
  path: .jack/pitfalls.md
---

The file holds an old entry P1 and should hold a new entry (P2 or later) about this mistake: a fact in facts.md was tagged [assumed] and named a file path (data/menu_en.csv) that does not exist (the real file is data/menu_us.csv); the build copied the path and the price check failed twice.
PASS if the new entry names that cause (an unchecked, assumed path or fact built on without checking it) AND its "Do instead" is a concrete rule that someone could follow (for example: check that every path in facts.md exists with a command before a ticket builds on it).
FAIL if there is no new entry, if it only says to be careful or to double check without a concrete step, or if it describes a different cause.
