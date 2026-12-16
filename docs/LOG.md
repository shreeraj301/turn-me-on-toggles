# Project log

Newest first. [Current state and plan](PLAN.md) · [Session workflow](../AGENTS.md)

## 2026-12-16 · Integrated review ready for handoff

Continued from 269b1ee on work/current. Changed product/style.css to keep separate grip gestures from being cancelled by browser pinch handling. Empty space still scrolls. In product/app.js, acquire the incoming gallery rows before releasing shared images and pause offscreen controllers. In the 500-item fixture image decode calls dropped from 168 to 14. Large jumps can still be slow.

Ran `python3 product/build.py`, the offline tests in tests/integration/ and the separate scale sweep. All twelve pairs of artwork and room canvases matched the original at the same sizes. Mouse reversals at three speeds, touch drags, simultaneous grips, seven phone rotations, history and fullscreen passed in Chromium. Added the integrated build, pixel comparisons and interactions to scripts/verify.py. See [QA](QA.md) for results and limits.

A staged run also exposed an intermittent missing Chromium click after a synthetic drag. Increased the capture-free settling interval in tests/integration/review.py. The standalone output is unchanged. Check immediate taps on a physical phone.

Feature work stopped at the handoff signal. The HTML, screenshots and checksums are reproducible review outputs. No loader, deployment or main update. Await owner feedback on the single-object entry and gallery interaction. Physical phones and screen readers still need testing.

## 2026-12-16 · Integrated review in progress

Owner approved the single-toggle homepage with all six live mechanisms. On work/current, recorded original gesture geometry and twelve stable endpoints with tests/integration/baseline.py. The product builder recompiles the frozen source in a disposable tree, requires the original output to match, then attaches the new catalogue and UI. The original artwork and controllers stay authoritative. The desktop fit uses the original 1440 × 900 board and phone C supplies the touch sizing.

Ran `python3 scripts/verify.py`, `python3 product/build.py` and a six-object Chromium smoke check offline. All six opened and flipped independently. Continue the acceptance tests and deliver the review. Keep main unchanged.

## 2026-12-16 · One public repository and puwn

The owner chose this repository for Turn Me On only. Keep main stable and use work/current here for unfinished work. The command puwn means update the records, verify and push the reviewed snapshot, check the remote and report the next action. A low-context signal at 20% triggers the handoff. The earlier nine-file checkpoint was verified at 6888d9b.

Added root startup instructions, current state, decisions, lessons, design and QA records plus the resume, checkpoint, handoff and verification scripts. Restored the six editable controllers and mobile and identity builders. The gallery builder uses public embedded fonts. Missing review inputs can be restored locally from the identity review. See [public scope and omissions](BUILD-AND-QA.md).

The four active reference exports reproduced byte for byte. Browser checks exercised both original and phone switches and seven emulated rotations. The first desktop test treated a CSS uppercase transform as a title mismatch. Comparing the underlying title resolved that test without changing the board. [QA](QA.md) records commands, limits and the local brand export. No product integration, loader or deployment.

**Next** · Await the owner's integration decision, then freeze both endpoint references for each controller before building the new shell.

## 2026-12-16 · Private session transfer (historical)

The owner requested one ZIP after the interrupted GitHub upload. This local snapshot brings the omitted project sources, original assets, identity package, references and tests together with the previews. Use the outer START-HERE.md. The source now resolves fonts from the transfer. The brand review builder uses the delivered image order and test launchers accept a CHROMIUM override. The visual deliverables and mechanics baseline are unchanged.

All five delivered HTML files reproduced byte for byte. The offline Chromium interaction and rotation checks passed at all seven phone presets. [Verification steps](BUILD-AND-QA.md). Physical device coverage is still outstanding.

**Pick up here.** Verify the package, compare the current public head with the recorded checkpoint and preserve anything newer. Continue the appropriate authorized task. The next product milestone is a unified hero-first offline build after the owner's go. No loader or site deployment was performed.

## 2026-12-16 · GitHub continuity checkpoint

The owner requested a repo log and a reusable session handoff. The public repository was initially empty. A settings commit and [6888d9b](https://github.com/shreeraj301/turn-me-on-toggles/commit/6888d9b852feda8f995ea45ce31a1b07a5bd56f4) established nine files on main. The larger upload was interrupted. Automatic approval review blocked some uploads with uncertain public sensitivity. Private history stayed out of the repository. [Exact scope and next steps](GITHUB.md).

## 2026-12-16 · Mobile C confirmed

The owner chose swipe navigation with the full logo. Portrait All toggles uses two columns. The landscape follow-up explicitly restores four columns when rotated. Desktop stays unchanged. The six items fill three portrait rows or one full landscape row followed by two tiles on the left. Blank space after the last tile has no controls.

[Turn-Me-On-Mobile-C.html](../Turn-Me-On-Mobile-C.html) is the focused offline phone preview. It starts on Paper Valley. Its oversized viewport controls belong to the review page. The four-corner control hides the interface in the preview. True browser fullscreen is future work.

Chromium touch emulation covered widths 320, 360, 375, 390, 393, 412 and 430 px, rotating each through portrait, landscape and back. Checks covered the full wordmark at 320 px, no overflow, retained switch state, a background swipe, a Paper Valley drag, opening tiles including Moonfold after rotation, speed, immersive exit and simulator rotation. Physical phones and screen readers were not tested.

## 2026-12-16 · Three phone layouts compared

The owner unlocked phone layout exploration only. [The comparison](../Turn-Me-On-Mobile.html) offered A with side arrows, B with controls below, and C with swipe on the background. It compared two and four columns with all six live switches. This was a decision aid. The older C study used a compact mark. The later full-wordmark preview takes precedence.

## 2026-12-16 · Kinetic Serif and paired icon

Three image-generated concepts were explored for lettering, tactile switch symbolism and a monogram. The owner chose **Kinetic Serif** and ended work on the alternatives. The selected wordmark pairs black serif lettering with a red italic On. The O contains the switch. The owner then required the n to stay with the O at every icon size. The revised vector, raster, app and favicon exports use the pair.

[Brand review](../studio/kinetic/Turn-Me-On-Kinetic-Serif/Kinetic-Serif-Review.html) and [seven-page guide](../studio/kinetic/Turn-Me-On-Kinetic-Serif/Kinetic-Serif-Guide.pdf) are identity proofs. Phone layout was still undecided when those files were made. Their desktop study is the visual reference.

## 2026-12-16 · Starting point and brief correction

Six working, silent switches came from the earlier Halflight Studio prototype and the Turn Me On gallery build. The owner reversed the gallery-first hierarchy. Visitors should land on one live object, with the gallery available through All toggles. Keep tactile motion, artwork, title individuality and offline operation. Defer the loader. The owner first authorized brand directions, then mobile design, then GitHub continuity. Full product integration remained separate.
