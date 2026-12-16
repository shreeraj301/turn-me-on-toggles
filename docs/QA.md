# Verification record

## 16 December 2026 · continuity setup

- The offline continuity tests check branch selection, divergence, wrong origins, incomplete state, restricted paths and remote SHA mismatch handling. They use simulated refs. Run them with `python3 tests/continuity.py`.
- The private transfer passed its original manifest checks. All five original HTML exports were reproducible there. The public verification target covers four current references. The historical three-direction comparison is outside that target.
- `python3 scripts/verify.py` reproduces the original six-switch gallery, the A/B/C phone comparison, chosen Mobile C and Kinetic Serif review. All four match their frozen bytes. The verifier checks the paired On paths and silent offline references.
- `python3 scripts/verify.py --browser` covers the original grid and Mobile C in offline Chromium. Each switch changes independently. The speed cycle, background swipe, Paper Valley drag, tile opening, grid drag, simulated immersive exit and rotation are exercised. No claim of true native fullscreen.
- Chromium touch emulation uses 320×568, 360×800, 375×667, 390×844, 393×852, 412×915 and 430×932. The grid goes from two to four columns and back, retaining poses and selection. The desktop check covers six reference objects in both color states. Its title comparison reads the underlying label because Split Flap intentionally uses uppercase styling.
- `python3 scripts/verify.py --export` checks 82 public kit files using the pinned renderer. The restricted early lettering raster is excluded. The full identity stays available in editable SVGs.

Test environment for this checkpoint used Python 3.12, Node 24, Playwright 1.62 and Chromium 158. Tests are local and repeatable. No background service is required.

## Still open

Real iOS and Android phones, VoiceOver, TalkBack, a unified desktop and phone application, actual fullscreen and deep-catalogue performance remain unverified. The setup checks reference behavior only. Add tests for the integrated product once that phase is approved.
