# Craft

How a skill is written. Read this before writing or editing any skill text.

## Progressive disclosure: three levels

A skill is loaded in three levels, and each costs context at a different time.

1. **Name and description:** in context in every session, always. About a hundred words at most.
2. **SKILL.md body:** in context whenever the skill loads. Under 500 lines; many projects set a tighter cap (Jack's is 150). The body is a router and the rules that always apply.
3. **Bundled files** (`references/`, `scripts/`, `assets/`): read or run only when a step names them. No size limit; a script runs without being loaded.

So: put in the body only what every use needs. Move a branch's detail to a reference file and say in the body exactly when to read it. Keep references one level deep (the body names them; they do not name each other in chains). A reference over 300 lines starts with a table of contents. A fragile or exact operation is a script, called through its interpreter (`python3 scripts/tool.py`), not a paragraph to retype.

## Name

Lowercase letters, digits and single hyphens, 64 characters at most. Name the job with a verb or the thing done (`root-cause-tracing`, not `debugging-helpers`). Never a vague noun: helper, utils, tools.

## Description

The description is the only thing an agent sees when it decides whether to load the skill.

- **A skill that loads by itself:** triggers only. Start "Use when", third person. Name the situations, symptoms and the user's real words, taken from the baseline requests. Aim under 500 characters; the hard cap is 1,024. No `<` or `>`.
- **Never summarize the workflow in the description.** An agent that reads "reviews the code between tasks" does one review and skips the body that asked for two. Say when, never how.
- **Say when not to use it** if a neighbour skill is close, naming the neighbour.
- **A typed skill** (`disable-model-invocation: true`) is never read for loading, so its description says what it does and what to type.

## Match the form to the failure

Write only what answers a failure the baseline showed. Then choose the form by the kind of failure:

| What the baseline showed | The right form | The wrong form |
|---|---|---|
| The agent knows the rule and skips it under pressure | A flat prohibition, an excuses table, a red-flags list | Soft guidance ("prefer", "consider") |
| Right rule, wrong output shape | A positive recipe: say what the output is, in order | A list of don'ts |
| A required part is left out | A required slot in a template | A reminder in prose near the template |
| The behaviour depends on a condition | A condition on something observable ("when the file exists") | A flat rule plus exemption clauses |

- **No nuance clauses.** "Don't X unless it matters" reopens the negotiation. Write a real exception as its own conditional.
- **Explain the why** in a clause. A rule with its reason is followed in cases the rule did not list.
- **Steps end in "Done when".** Each step says what proves it is finished.

## The excuses table

For a skill that enforces a rule, the baseline's excuses are its best material.

1. Copy every excuse the baseline helper gave, word for word.
2. Write each as a row: `| Excuse | Reality |`. The reality is one or two plain sentences. Example: "It is a single short file" | "Short skills load in every session that matches them. The gates take minutes."
3. Close each loophole by name. Not only "write the baseline first", but what does not count: a run you remember, a run with the skill named in the task, a note that says untested.
4. Add a short red-flags list: the thoughts that mean stop and go back.
5. After each test round, add the new excuses it produced, and test again.

Do not write an excuses table for a failure of shape or of a missing part: prohibitions make those worse. Use the form table.

## Body shape

A goal line. The mode or path table when there is a choice. Numbered steps, each with its "Done when". The rules that hold everywhere. What the report or output is. One real, runnable example beats three invented ones; no multi-language sets, no fill-in templates where a real one exists. Write for any reader: name a capability before a tool name, and say what to do when the tool is absent. No narrative of how the skill came to be.

## Files of its own

A skill names its own files by a path relative to its folder, never by an absolute path that breaks when the folder moves. A path outside the skill is marked with how to tell it is there and what to do when it is not.

## Before calling it written

- `check lint` exits 0.
- Every sentence is one an agent will act on. Cut the rest.
- No private names, figures, accounts or secrets from the session that taught it.
- Wording the owner gave is used word for word.
