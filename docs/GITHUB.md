# GitHub continuity

[shreeraj301/turn-me-on-toggles](https://github.com/shreeraj301/turn-me-on-toggles) is the only project repository. The starting point was [6888d9b](https://github.com/shreeraj301/turn-me-on-toggles/commit/6888d9b852feda8f995ea45ce31a1b07a5bd56f4), with nine tracked paths. Always query current refs. That historical SHA is never a reset target.

## Pick the correct checkout

Run `python3 scripts/resume.py`. It fetches GitHub branch tips, checks the local branch and reports dirty files. `--offline` skips remote verification. A fresh clone starts on main.

- If work/current is absent, equal to main or already included in main, use main.
- If work/current contains newer unfinished work, read its STATE and resume there. With a clean tree, use `git switch work/current` if it exists locally, otherwise `git switch --track origin/work/current`. Compare local work before fast-forwarding.
- If the tips diverge, inspect both states and `git log --left-right --oneline origin/main...origin/work/current`. Preserve both histories. Resolve and retest on the work branch before advancing a stable branch.
- To begin an unfinished checkpoint from a clean main without an existing work branch, use `git switch -c work/current`. Advance a stale work branch only by fast-forward after inspection. Once ready and authorized, fast-forward main to tested work. Never overwrite another agent's changes.

## Checkpoint and puwn

The agent writes the substantive updates. The scripts check them and operate on the explicitly staged snapshot. A shell cannot infer decisions from chat.

1. Record the current scope, result, unresolved failures, current file or function and exact next action in [STATE](STATE.md). Update the milestone in [PLAN](PLAN.md) and prepend a dated [LOG](LOG.md) entry. Update supporting docs when their content changes. Keep all six state field labels.
2. Inspect `git status --short`. Review each path, including binary content, before staging it by name. Always review `git diff --cached` and `git diff --cached --stat`. Never bulk-add workspace contents. The automated scan is only a backstop.
3. Preview with `python3 scripts/checkpoint.py` or `python3 scripts/handoff.py --browser`. The latter includes the offline tests. The default behavior makes no commit or push. The staged tree is tested in an isolated directory.
4. For a milestone use `python3 scripts/checkpoint.py --push -m "Describe the verified milestone"`. For **puwn** use `python3 scripts/handoff.py --browser --push -m "Describe this checkpoint"`. If only docs changed, the browser flag is optional. Never claim an omitted check ran.
5. The push requires the expected GitHub origin, checks the parent and performs a normal fast-forward push to the current branch. It reads the remote SHA back. Check `git status --short --branch` afterward. Give the owner a short handoff with the verified commit URL, test evidence, limitations and a single next step.

## Interrupted work

At 20% remaining, stop starting new work and hand off. If no percentage is exposed, checkpoint at each meaningful milestone. At imminent cutoff, use work/current, write **Status: interrupted** and preserve next actions, incomplete files, failing commands and missing tests. Stage STATE with the reviewed work. Run `python3 scripts/handoff.py --emergency --push -m "Preserve interrupted work"`. This skips builds and requires the state record. On resume, reconcile PLAN and LOG and rerun checks before continuing. The last verified remote commit is the recovery boundary.

If a push fails after a local commit, keep it. Check the remote ref before retrying, compare all unpushed commits and inspect the diff. If it already points to the expected revision, verify and report that result. For a known safe fast-forward, push the reviewed commit and verify with `git ls-remote origin refs/heads/main` or the equivalent work/current ref. Do not make a duplicate commit.

If the terminal has read-only access but the authenticated GitHub connector can write, run the preview above, use only the reviewed tree and current remote parent, compare its Git tree ID, then update the named branch without force with its expected old SHA. Verify the remote via a fresh fetch. If neither path can write, report the exact blocker and outstanding local files.

## Public boundary

Keep private archives, transcripts, credentials, local paths, previously rejected files and machine-specific runtimes out of all branches. The original transfer and older proposals are unnecessary for normal development. The [build guide](BUILD-AND-QA.md) lists historical omissions. A checkpoint does not trigger deployment.
