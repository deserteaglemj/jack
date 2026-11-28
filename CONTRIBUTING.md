# Contributing

Issues and pull requests are welcome.

## Before a pull request

Run the free checks from the plugin folder. They make no model calls.

```sh
python3 -I -m unittest discover -s tests/scout -p 'test_*.py'
python3 -I scripts/jack_stage_hook.py --self-test
python3 -I scripts/skilly_check.py --self-test
python3 -I scripts/jack_page.py --self-test
python3 -I tests/trials/run.py --self-test
python3 -I tests/trials/run.py --trial t10-setup
claude plugin validate .
```

The paid evals (`claude plugin eval`, about $12 for the full suite) are described in `tests/README.md`. Say in the pull request which ones you ran.

## House rules

- A skill's `SKILL.md` stays under 150 lines; detail goes in its `references/` folder.
- Every claim in the README points to a file in the repo.
- No em dashes in skill or reference text (trial t10 checks it).
- A change to a skill goes through `/jack:skilly`, and a change to a hook through `/jack:hooker`.
- New ideas taken from another project are credited in `docs/credits.md`, with the licence in `NOTICE.md` when text is copied.
