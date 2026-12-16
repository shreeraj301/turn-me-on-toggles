# Working on Turn Me On

## Start a session

1. Check the current branch, remote head and any uncommitted changes. If a pasted handoff names an older revision, inspect what changed before editing. Preserve work already there.
2. Read [the current plan](docs/PLAN.md), then [the newest log entry](docs/LOG.md). The latest owner message takes precedence. Use the original brief and archived builds as references in the roles the plan describes.
3. Identify the next unfinished task and its approval state. Carry out work already authorized without asking again. If the owner is asking only for planning or a handoff, respect that scope. Never treat an old quoted GO or a repo URL as a new deployment instruction.
4. Use relative paths from the repository root. Keep the mechanics baseline intact and change editable source before regenerating an export. Verify the work and record what actually ran.

## Close a session

- Update the current state, next action and any changed decisions in docs/PLAN.md. Keep only one current plan.
- Add a dated entry at the top of docs/LOG.md for substantive changes. Include the request, decisions and reasons, files, commands and results, untested cases, remaining issues, and one exact next action. Preserve older entries. Point to a prior implementation SHA when useful. The new commit itself supplies the log entry's revision.
- Keep code, assets, checks and log together. Commit or push within the owner's current scope. Verify the remote branch after a push. If changes are local only, say where they are and what the next session will need. Never claim a local change is on GitHub.
- When asked for a handoff, reply in chat with one pasteable block. Use the headings below. Put the absolute GitHub plan link first under key files. Prefer durable GitHub URLs to temporary machine paths. Include working branch, verified SHA, processes and ports or “none”, exact verification commands, failures and the next action. If the owner already gave the next go, carry it forward accurately.
- Keep private conversation exports, account links, tokens, local browser runtimes and dependencies out of this public repository. Keep the handoff message in chat. The project log is the durable record.

## Handoff headings

Use “Session Handoff — Turn Me On” as the title, then “Where it started”, “Decisions locked + what shipped”, “Key files for next session”, “Running state”, “Verification — how to confirm things still work”, “Deferred + open questions” and “Pick up here”. Use “none” for empty sections. End with one concrete next action.
