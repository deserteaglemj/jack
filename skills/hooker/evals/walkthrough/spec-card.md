On PreToolUse [Bash] at project scope, a gate hook
checks whether a `git commit` command's message is just "wip" (any letter case) and answers deny
with the reason, the command to use instead, and the off switch (WIP_COMMIT_GUARD=off).

  must fire:  git commit -m wip                         -> deny
  must fire:  git add -A && git commit -am 'Wip'        -> deny
  must pass:  git commit -m "add login form"            -> silent
  near miss:  git commit -m "wip: add login"            -> silent   (wip starts a longer message)
  near miss:  echo "git commit -m wip"                  -> silent   (the words are text, not a commit)
