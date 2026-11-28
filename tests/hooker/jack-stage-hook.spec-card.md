# Spec card: the Jack stage hook

```
On SessionStart [startup|resume|clear|compact|fork] and UserPromptSubmit at plugin scope, an advisory hook
checks the project's .jack folder for open runs and answers with one block of context, or nothing.

  must fire:  SessionStart (source startup) in a project whose .jack/hook-run/state.md says Run: active
             -> context
  must fire:  SessionStart (source fork) in that project
             -> context
  must fire:  a prompt whose transcript holds a Write to .jack/hook-run/state.md stamped as state.md was written
             -> context
  must pass:  a prompt whose transcript holds a Read of the run five minutes earlier, its result, and a citation
             -> silent
  near miss:  a prompt whose transcript holds a Write to the run ten minutes before state.md changed
             -> silent
  near miss:  a prompt whose transcript holds a Write, stamped now, to the longer folder .jack/hook-run-two/
             -> silent
  near miss:  a prompt with no transcript_path still gets the line
             -> context
  near miss:  a prompt whose transcript_path is a folder still gets the line
             -> context
  near miss:  a PreToolUse payload, which this hook is not for
             -> silent
  near miss:  SessionStart in /no-such-folder-for-this-test
             -> silent
  unreadable: a UserPromptSubmit payload with no cwd
             -> silent
  off switch: JACK_STAGE_HOOK=off at SessionStart
             -> silent
```

The cases are in `jack-stage-hook.cases.json` beside this file, each under the name on its line above (kind, then the words). Trial t12 runs them from a fixture project whose `state.md` and transcripts are written at test time, because the rule compares their times.

Base rate, counted 2026-11-28 from two days of transcripts: with the first filter (the transcript mentions the run folder) 11 of 31 per-prompt lines still went to a session that had only read the run; before any filter it was 93 of 121. Replayed on the same transcripts, the last-writer rule gives each of the 8 most recent runs exactly one session (the table is in the run's ticket 01). The base rate of the harm itself (a session drifting off its run) is not measured: the hook was built on request.

Failure policy: advisory. Unreadable input or any error: silent, exit 0. A transcript it cannot read: the line is sent. Off switch `JACK_STAGE_HOOK=off`. Timeout 5 s, budget a median under 100 ms.
