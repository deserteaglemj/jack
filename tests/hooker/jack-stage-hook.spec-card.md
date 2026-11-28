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

```
On Stop at plugin scope, a gate checks whether this session's active Jack run has stages left with
nothing in flight, and answers {"decision": "block", "reason": "<run, Stage, Next, go on or pause>"}, or nothing.

  must fire:  build, ground (no rows), check (all done), look-back (one ready) or interview, each with a
             last message ending in the stage line and nothing in the background     -> block
  must pass:  a question round, an approval card, a Final report, an interview question with a **Next:** line,
             a finished run                                                           -> silent
  control:    each must-fire input with one field flipped: stop_hook_active true, a background task,
             a scheduled wakeup, Run: paused, every open ticket blocked               -> silent
  near miss:  a reply with no stage line; a stage line quoted inside a sentence; another session's
             transcript; a write ten minutes before state.md changed                  -> silent
  unreadable: no transcript_path, a status it cannot read, no last message, no cwd    -> silent
  off switch: JACK_STAGE_HOOK=off on the first must-fire case                         -> silent
```

The cases are in `jack-stage-hook.cases.json` beside this file, each under the name on its line above (kind, then the words). Trial t12 runs them from a fixture project whose `state.md` and transcripts are written at test time, because the rule compares their times.

Base rate, counted 2026-11-28 from two days of transcripts: with the first filter (the transcript mentions the run folder) 11 of 31 per-prompt lines still went to a session that had only read the run; before any filter it was 93 of 121. Replayed on the same transcripts, the last-writer rule gives each of the 8 most recent runs exactly one session (the table is in the run's ticket 01). The base rate of the harm itself (a session drifting off its run) is not measured: the hook was built on request.

Failure policy: advisory on SessionStart and UserPromptSubmit; on Stop a gate that blocks only on the must-fire shape and lets every doubt through. Unreadable input or any error: silent, exit 0. A transcript it cannot read: the per-prompt line is sent, the stop is let through. Off switch `JACK_STAGE_HOOK=off` for all three events. Timeout 5 s, budget a median under 100 ms.

Stop cases: each state.md in `stop-states/` is a copy of a real run's file, and each case name says which run and which field was changed, if any; the fixture copies it into `stop/<name>/.jack/hook-run/` at test time so the owner transcript's write matches its time. The last messages are real final texts of 2026-11-28 Jack sessions, cut down (a changed stage line is named in the case); the background task and cron entries are the docs' own sample Stop input.

Base rate for Stop, counted 2026-11-28 with `tests/replay_stop_guard.py` (its header says what it cannot see: state.md written by shell calls, helpers' and other sessions' writes, crons): over 657 turn ends in 36 session files the rule refuses none. The first draft of the rule, without the stage-line and **Next:** tests, refused 22, every one an interview-stage run whose session was answering the owner about something else or asking him a question; a second draft that found the stage line anywhere in the message refused a turn that ended on a question after it. Those tests come from that replay. No drop after approval was seen (research F2), so the replay shows the guard staying quiet, not catching one: built on request.
