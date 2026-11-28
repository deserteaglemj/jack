# Security

Jack is plain Markdown, JSON and Python (standard library only). It runs on your machine inside Claude Code.

## Report a problem

Open a private report: the repository's **Security** tab, then **Report a vulnerability**. Please do not open a public issue for a security problem. You will get a reply within 7 days.

## What Jack does on your machine

- Two hooks run local Python on each prompt and at session start. They add a reminder line and block nothing. Switch them off with `JACK_STAGE_HOOK=off` and `JACK_SCOUT=off`.
- `scout` reads the skill folders on your machine and keeps a cache in `~/.cache/jack-scout`.
- When you ask `scout` to pick a skill and `ANTHROPIC_API_KEY` is set, it sends the Claude API your need, a line of context, and for up to 10 candidate skills the name, the first 300 characters of the description and a short excerpt. Switch that off with `JACK_SCOUT_JUDGE=off`.
- `research` uses the web through your own tools.
- Jack never pushes, publishes, pays, messages, deletes for good or touches a secret on its own. Those steps become blocked tickets that wait for you.
