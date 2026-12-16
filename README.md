# Turn Me On

Six silent, tactile switches. The offline review opens on one live object, Paper Valley. The desktop composition is locked, the identity is Kinetic Serif and the phone choice is Mobile C.

**New session** → [Start here](START-HERE.md) · [Current checkpoint](docs/STATE.md) · [Plan](docs/PLAN.md) · [Project log](docs/LOG.md)

**Build the integrated review** with `python3 product/build.py` from the checkout. Open `dist/Turn-Me-On.html` in a browser. Use desktop arrows or swipe empty space on phones. In All toggles, drag a switch in place or tap its tile to open it. Use G for the gallery, F for fullscreen and Escape to exit. See [QA](docs/QA.md).

| Frozen references | Purpose |
| --- | --- |
| [Mobile C](Turn-Me-On-Mobile-C.html) | Approved phone layout. Swipe empty space, drag the object, open All toggles and rotate. |
| [Original live build](handoff/Turn-Me-On-Handoff/baseline/Turn-Me-On.html) | Six original controllers and physical behavior. Its gallery-first entry is obsolete. |
| [Kinetic Serif review](studio/kinetic/Turn-Me-On-Kinetic-Serif/Kinetic-Serif-Review.html) | Locked desktop board, paired On icon and lettering. |
| [Brand guide](studio/kinetic/Turn-Me-On-Kinetic-Serif/Kinetic-Serif-Guide.pdf) | Identity rules. [Mobile C](docs/BRIEF.md) supersedes the guide's phone study. |
| [Earlier mobile comparison](Turn-Me-On-Mobile.html) | Historical A/B/C comparison and frozen font source. |

The review is self-contained and silent. Deployment is deferred.

## Continue development

Run `python3 scripts/resume.py` from a Git checkout. Run `python3 scripts/verify.py` with Python 3.10+ and Node 18+ to reproduce the four current reference HTMLs. The [build guide](docs/BUILD-AND-QA.md) includes browser checks and local brand export instructions.

**puwn** is this project's instruction to check the work, update the handoff records, push the reviewed checkpoint to this repository, verify the remote and return the next action. See [agent instructions](AGENTS.md) and [GitHub procedure](docs/GITHUB.md). All branches are public.

[Brief](docs/BRIEF.md) · [Decisions](docs/DECISIONS.md) · [Design](docs/DESIGN.md) · [QA](docs/QA.md) · [Lessons](docs/LESSONS.md)
