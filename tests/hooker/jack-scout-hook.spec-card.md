# Spec card: the Jack Scout hook

```
On UserPromptSubmit at plugin scope, an advisory hook
checks the prompt against the names and descriptions of every installed skill and answers with one line
naming the three closest, or nothing.

  must fire:  a real prompt ("help me review a code diff before I commit it")   -> context
  must pass:  a short reply ("yes"), an empty prompt, a subagent's prompt, JACK_SCOUT=off   -> silent
  near miss:  a 19-character prompt ("review my code diff"); a payload with no prompt field   -> silent
```

Base rate: built on request (the owner, 2026-11-28: one light per-prompt hook stays). The hook it replaces fired about 8,000 times in 14 days and its pick was used within 20 minutes on 8% of prompts, so most lines will go unused; this one costs no API call and about 40 ms.
Spec read: `UserPromptSubmit input` (fields `prompt`, `cwd`, `session_id`) and `UserPromptSubmit decision control` (`hookSpecificOutput.additionalContext`), code.claude.com/docs/en/hooks.md, saved 2026-11-28. The event can block; this hook never does.
Off switch: `JACK_SCOUT=off`. Timeout 5 s. Budget: median under 100 ms. Logs nothing.
