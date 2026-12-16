# Turn Me On · resume here

Use **one public repository**, [shreeraj301/turn-me-on-toggles](https://github.com/shreeraj301/turn-me-on-toggles). All paths below are relative to the checkout. No previous chat or transfer archive is required to run the reference checks.

1. Read [AGENTS.md](AGENTS.md). Run `python3 scripts/resume.py` from the checkout. It fetches branch tips, shows local changes and prints the current record. Follow a newer `work/current` checkpoint before editing. Preserve any divergent work.
2. On that branch read [STATE](docs/STATE.md), [PLAN](docs/PLAN.md), the latest entry in [LOG](docs/LOG.md) and the [owner brief](docs/BRIEF.md). Stop reading history once the immediate task and its approval are clear.
3. For implementation consult [design](docs/DESIGN.md), [decisions](docs/DECISIONS.md), [lessons](docs/LESSONS.md) and [QA](docs/QA.md). Open the [live phone preview](Turn-Me-On-Mobile-C.html) locally and the desktop board in the [identity review](studio/kinetic/Turn-Me-On-Kinetic-Serif/Kinetic-Serif-Review.html). The original [grid](handoff/Turn-Me-On-Handoff/baseline/Turn-Me-On.html) is the reference for motion.
4. Run `python3 product/build.py` to produce the current integrated review at `dist/Turn-Me-On.html`. Run `python3 scripts/verify.py` with Python 3.10+ and Node 18+. See [browser setup](docs/BUILD-AND-QA.md) and [recovery](docs/GITHUB.md). Work from the plan's next approved action.

The owner can say **puwn** to close a session. Update the project records, check and push the reviewed work, verify GitHub and give the next action in chat. This is separate from approving a product pass.

### Prompt for a new session

> Resume Turn Me On from https://github.com/shreeraj301/turn-me-on-toggles. Read the root START-HERE.md and AGENTS.md. Compare main with work/current, preserve newer work and use the active STATE. Continue the last authorized task or report the pending decision. Keep the design and mechanics locked.
