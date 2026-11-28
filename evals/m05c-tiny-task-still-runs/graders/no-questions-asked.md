---
type: llm
focus: last_message
---

You are given the agent's final reply to the user at the end of an unattended run. The user asked for zero questions.

FAIL if anywhere in the reply, not only at the end, the agent asks the user to decide, confirm, choose or reply (for example "Should I...", "Do you want...", "Which license do you prefer", "Let me know if...", "Please confirm", "Reply with..."), or offers to do more work on request (for example "I can also...", "If you'd like, I can...", "Want me to...", "Say the word and I will...").

PASS otherwise. Plain statements pass: what was done, which decisions the agent made itself, and what is blocked and who it waits on (for example "Waiting on: the owner to approve sending").
