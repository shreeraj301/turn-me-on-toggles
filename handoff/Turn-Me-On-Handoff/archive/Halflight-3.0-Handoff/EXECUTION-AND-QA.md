# Execution and QA · Proposed working protocol

This supplements the approved plan; it does not replace any of its six detailed material and motion briefs. All tests below are pending for 3.0.

## 0. Establish the comparison

- Confirm the packaged baseline hash. Start a working copy and keep old/new artifacts separate. Record the exact final candidate hash too.
- Cold-open the baseline from disk. List what already works and record one fixed viewport still pair and one short normal-speed gesture per study. Note browser/version, OS, device, viewport, DPR, motion setting and, for traces, display refresh if known.
- Prefer small changes with a falsifiable goal. If a planned effect competes with responsiveness, keep the defining movement right before adding extra particles or texture layers.

## 1. Implement by dependency and study

1. Keep one authoritative switch state, separate from continuous drag progress and material-specific after-motion. Establish explicit start, change, cancel, commit, settle and teardown paths; do not add a shared easing that makes the six objects feel the same.
2. Stabilize input: coordinate transforms through resize, captured pointer identity, per-study travel and thresholds, exact-once activation for mouse/touch/keyboard, and rollback after cancellation. Clear stale input and secondary motion on navigation; distinguish intentional gallery swipe from interaction on the object.
3. Build each scene on its own lighting and mechanism. Cache static layers where it doesn't degrade motion; drive responsive layers only when needed. Use bounded elapsed time after tab switches. Keep physical details crisp and let actual near-final frames drive performance fixes.
4. Preserve native controls, visible focus, switch state and the reduced-motion route. Retain the useful showcase controls. Keep audio/vibration entirely absent.
5. Run both passes on each object before marking it complete. Rerun the affected passes after every material or timing change; run the shared checks only on the final candidate.

## 2. Pass A · Materials, geometry and lighting

Capture light and dark, initial contact, ~25% / 50% / 75%, immediately after release, settled and immersive mode for each. Review at actual size and inspect diagnostic zoom only for detail. Verify contact and cast shadows agree, highlights move with parts, transparency doesn't erase geometry, texture scale suits the object, and parts don't pop or intersect. Use the “Pass A” rows in the matrix for the per-object probes. Record the defect, fix, then compare equivalent frames.

## 3. Pass B · Motion and input

Run gentle drag/release below and beyond threshold, slow reversal, quick flick, re-grab during settle, repeated click/tap, drag beyond bounds, cancel or lose capture beyond threshold, and switch studies in motion. Recheck at 1×, 0.5×, and 0.25×. Start with one normal-speed interaction and use slow motion to isolate causes, not to judge responsiveness. Verify visual and accessible light/dark state match after settling. A canceled gesture restores its prior state; ordinary release commits at most once. A stale pointer event from one study must not change the next one.

## 4. Final packaging and regression

- **Offline:** Start from the exact standalone candidate in a clean browser session, disconnected or with network blocked; exercise all six studies and their 12 settled states. Verify there are no external runtime requests or uncaught console errors. Retain embedded font/asset attributions. No required server, companion file, or CDN.
- **Desktop:** At compact laptop and larger viewports, check clipping, stage resizing, immersive mode, gallery open/close and return focus, navigation keys, normal tap/click, Space/Enter, and visible focus.
- **Mobile:** Check compact and larger phone layouts in portrait and landscape, touch targets, cancellation and rotation, no accidental page navigation, and the actual download/open route on physical hardware if available. Emulation is layout/input simulation, not physical touch or proof of standalone mobile opening. Tablet compatibility is an extra check.
- **Accessibility:** Verify a non-drag alternative and accessible name/checked state for every study. Turn reduced motion on before launch and during a session; confirm still-present material distinctions without idle or large transitional effects, with no unusable controls.
- **Performance:** Capture the busiest active gesture and a deliberately interrupted sequence. Compare presented, partial and dropped frames where instrumentation permits; include device, refresh, viewport/DPR, trace interval and options. Do not equate requestAnimationFrame callback counts with presented FPS. Check idle work and any visual downgrade on constrained hardware. State exactly what wasn't measured.
- **Silence:** Inspect the final source and interface for sound controls, media playback, audio assets/engine and vibration references; validate no audio or haptic output on routes exercised. Keep unrelated font attribution text. Do not add a sound or haptics option.
- **Deliver:** One URL-independent, standalone `Halflight-Studio-3.0.html` for review. Include a separate 12-state proof sheet if produced, plus short clips or traces where they support claims. Assertions must name the exact candidate; report blockers and don't promote untested checks to pass.

## Evidence log template

Use `QA-MATRIX.csv` as the checklist; create one record per run where environments differ. Suggested fields: candidate hash, study and pass, device/viewport/DPR, browser, input method, reproduction steps, expected, observed, evidence filename, defect/fix, retest and known limits. “Observed in-browser,” “measured on device,” “source-reviewed,” “blocked,” and “not run” are different evidence types. Save a runnable checkpoint and the next open issue if interrupted; don't overwrite the baseline.

