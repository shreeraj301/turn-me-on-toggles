# Verification record

## 16 December 2026 · integrated offline review

- `python3 product/build.py` produced 3,581,086 bytes. The review digest is in [STATE](STATE.md). No external requests or browser errors occurred during offline interaction checks.
- `python3 tests/integration/endpoints.py` compared SHA-256 of the RGBA pixels of both canvases for each object at both endpoints, with reduced motion and matching object widths at 1440 × 900. All 24 canvas comparisons matched. This covers the artwork and lighting, independently of the new controls.
- `python3 tests/integration/review.py` passed all six touch gestures in both views, two simultaneous drags on Paper Valley and Moonfold, mouse reversals at all three speeds, cancellation and blur. Verified direct routes, invalid routes, reload, Back, Forward, keyboard actions, seven emulated portrait to landscape round trips, native Chromium fullscreen entry and exit, and fallback on rejected fullscreen.
- A capture-free rerun timed out on the mobile fullscreen tap. Chromium delivered pointer up without a click after a synthetic swipe. The test now waits 1.25 s for the scene to settle before the tap. Check rapid post-drag taps on hardware.
- The original two-finger test failed when the browser claimed both touches as a pinch. Scoped vertical panning and the grip rule in product/style.css fixed it. The background still supports zoom and scroll. The scale test now checks the actual set of unique image keys. Its initial assumption of twelve was wrong.
- `python3 tests/integration/scale.py` passed 7, 10, 50, 100 and 500 repeated entries, insertion, reversal, independent slug state, deep return focus and touch scrolling. In a 1024 × 700 reduced-motion Chromium run, the 500-item fixture retained 12 mounted items, 8 active and 24 canvases at the end. Opening one retained two canvases. Decoding stayed at 14 calls through the scroll sweep. JS heap after collection went from 2.86 to 3.02 MiB, excluding GPU and native allocations. The Space event to first animation frame was 17.3 ms in that sample.
- Abrupt jumps across the 500-item fixture took a median 600 ms for two animation frames and a maximum 771 ms here. These are synthetic jumps with repeated artwork. The six-item product fits on one screen. Profile rendering before adding a large catalogue.

## 16 December 2026 · continuity setup

- The offline continuity tests check branch selection, divergence, wrong origins, incomplete state, restricted paths and remote SHA mismatch handling. They use simulated refs. Run them with `python3 tests/continuity.py`.
- The private transfer passed its original manifest checks. All five original HTML exports were reproducible there. The public verification target covers four current references. The historical three-direction comparison is outside that target.
- `python3 scripts/verify.py` reproduces the original six-switch gallery, the A/B/C phone comparison, chosen Mobile C and Kinetic Serif review. All four match their frozen bytes. The verifier checks the paired On paths and silent offline references.
- `python3 scripts/verify.py --browser` covers the original grid and Mobile C in offline Chromium. Each switch changes independently. The speed cycle, background swipe, Paper Valley drag, tile opening, grid drag, simulated immersive exit and rotation are exercised. No claim of true native fullscreen.
- Chromium touch emulation uses 320×568, 360×800, 375×667, 390×844, 393×852, 412×915 and 430×932. The grid goes from two to four columns and back, retaining poses and selection. The desktop check covers six reference objects in both color states. Its title comparison reads the underlying label because Split Flap intentionally uses uppercase styling.
- `python3 scripts/verify.py --export` checks 82 public kit files using the pinned renderer. The restricted early lettering raster is excluded. The full identity stays available in editable SVGs.

Test environment for this checkpoint used Python 3.12, Node 24, Playwright 1.62 and Chromium 158. Tests are local and repeatable. No background service is required.

## Still open

Real iOS and Android interaction, system fullscreen behavior on those devices, VoiceOver, TalkBack and performance with unique artwork at scale remain unverified. Chromium emulation does not cover these.
