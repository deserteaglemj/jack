# How a run works

## Two ways to start

- **One line:** "jack: add CSV export to the invoices page". Jack takes the auto path and reports at the end: what shipped with proof, every ruling, every blocked ticket, what is unproven.
- **Interview first:** "jack, interview me about the invoice export". You answer rounds of questions, then approve once on a short card with the key facts and any decision still yours; after that Jack asks nothing.

A small clear task (one ticket, no open decision) takes the size gate: a three-line intent, one ticket, the same build and check.

## The run folder

Each run lives in `<project>/.jack/<feature-slug>/`: `state.md` (read first on resume), `intent.md`, `facts.md`, `issues/`, `rulings.md`, `deferred.md`, `base.txt`, `summary.md`. Project-wide, `.jack/principles.md` (optional, yours) and `.jack/pitfalls.md` (written by look-back). Full layout: `skills/jack/references/run-folder.md` and `templates.md`.

A sample run folder is in [`examples/order-export/`](../examples/order-export/).

## Homes

On a first run in a project Jack writes `.jack/homes.md`: one line per kind of output and where it goes. It uses a home the project already has and creates each missing one (`decisions/log.md`, `GLOSSARY.md`, `outputs/`, `.jack/backlog.md`). Run folders live in `.jack/<feature>/`, are listed in `.jack/INDEX.md`, stay local (`.jack/` is added to `.gitignore`) and are never deleted.

The debugging method draws on Superpowers' systematic debugging; the map path and the glossary and decision notes draw on Matt Pocock's wayfinder and domain modeling skills. All of it is rewritten in Jack's own words.
