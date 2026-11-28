# Wiring

Read at step 6. Take the part for the scope on the spec card. In every scope the command string in the config is the exact string step 5 tested.

## A plugin's hook

1. The script goes in the plugin's `scripts/` folder; the entry goes in `hooks/hooks.json`, inside the `hooks` wrapper:
   ```json
   {
     "hooks": {
       "<Event>": [
         { "matcher": "<matcher, when the event takes one>",
           "hooks": [ { "type": "command",
                        "command": "python3 -I \"${CLAUDE_PLUGIN_ROOT}/scripts/<hook>.py\"",
                        "timeout": 5 } ] }
       ]
     }
   }
   ```
   Quote `${CLAUDE_PLUGIN_ROOT}` so a path with a space still works. An advisory hook's command ends in `|| true`; a gate's never does (`failure-policy.md`, "A script that is not there").
2. Validate: `claude plugin validate <plugin folder>` exits 0 and lists the hook.
3. Add a no-model test that runs the cases file through the runner, beside the plugin's other tests, so a later change cannot silently break the hook.
4. Say in the plugin's docs what the hook does and name its off switch.

A plugin's hook reaches every project the plugin is enabled in. That widens step 1's "who receives it" count: check it again before release.

## A project or user settings hook

Changing a settings file is a change to how every session behaves. Wire it only when the owner's request asked for this hook to be installed at this scope; otherwise stop here, write the exact entry and the target file into the report as `Waiting on: the owner`, and treat the hook as built but not wired.

1. Copy the settings file to a dated backup beside it before the edit (when present: `.claude/settings.json` in the project for project scope, `.claude/settings.local.json` for a personal project hook, the settings file in the user's Claude folder for user scope).
2. Add the entry with a script that loads the JSON, appends your handler under its event and writes it back. Hand edits to a large settings file drop commas.
3. Check: the file parses as JSON; a diff against the backup shows your entry and nothing else; the hook count for that event rose by exactly one.
4. The script lives where the scope lives: in the project for project scope (`.claude/hooks/`), in a tools folder the user already keeps for user scope.
5. Write down how to undo it: the backup's path and the one entry to remove.

When you are wiring into a settings file and this machine has its own hook-wiring skill (present when `~/.jack-local/.claude/skills/create-hook/SKILL.md` exists), read its wiring and registration steps and do them too: it knows this machine's health checks and guard registry. A hook that is built and not wired skips this.

## Check that it loads

Hooks are read when a session starts. Open a new session, then confirm the hook is listed (`/hooks` in the terminal app) or look for its line in the debug log (`claude --debug`) before step 7's two live calls.
