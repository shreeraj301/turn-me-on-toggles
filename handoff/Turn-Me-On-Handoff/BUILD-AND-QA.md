# Reproducing the baseline

Open baseline/Turn-Me-On.html directly. It still starts with the gallery. This is intentional preservation of the previous iteration. It has no external runtime dependencies.

With Python 3.10+ and Node.js 18+ on PATH, run the following from the unpacked handoff directory in a working copy. No npm packages are needed.

```sh
cd source
python3 tmo/build.py
python3 -c "from pathlib import Path as P; assert P('tmo/Turn-Me-On.html').read_bytes() == P('../baseline/Turn-Me-On.html').read_bytes()"
```

The equality check is for an unedited build only. The script checks JavaScript syntax with Node, then writes tmo/Turn-Me-On.html, tmo/dist/index.html and synthetic trial7.html and trial100.html in tmo/. To use the optional layout harness, copy tests/layout.html beside the generated trial files and open it through a local HTTP server rooted at source/tmo. For example, from source run `python3 -m http.server 8000 --bind 127.0.0.1 --directory tmo` and open http://127.0.0.1:8000/layout.html. Its iframes are only test fixtures. Adapt its labels, routes and initial screen expectations for the new hierarchy.

## Source map

- tmo/shell — markup, CSS, hero controls, grid and item template. Remove visible masthead, detail hint and tile expand icon. Relocate arrows and pace control. Make hero visible first without a flash of thumbnails.
- tmo/shared — models, ordered catalogue, shared decoded image cache, scheduler and per-item controller initialisation. Add unique title metadata here.
- tmo/life — sizing, asset acquisition, visibility, cancellation and cleanup. Preserve the visible artwork's resolution and shading.
- tmo/nav — registration, observers, layout, routes, keyboard, gestures and focus. Replace the existing click targets and history semantics together.
- src/base, bodies, valley, lamp, flap, tide, lens and fan — drawing helpers and embedded WebP materials, simulation and six live renderers. All use a 1000 × 600 coordinate system.
- src/input and src/frame — pointer logic and animation. The frozen public comparison supplies five font faces. src/tail holds licence notices. src/nav and src/studies belong to the earlier implementation and are not active navigation.
- tmo/build.py uses exact string substitutions in the older source fragments. Inspect replacements before editing them. Validate the emitted code. Prefer extracting clean modules from the verified output before major refactoring. Avoid changes only in generated files.

## Test record and limits

The previous desktop Chrome review covered independent drags, hero enlargement via the old corner arrow, keyboard navigation and state restoration. Fixed-size frames included 320 × 568, 390 × 844, 560 × 320 and 768 × 836. Reordered seven-item and 100-item fixtures reused the same six models. With 100 entries in a 765 × 790 frame, six art surfaces were allocated at the top, 14 briefly during a jump, seven after settling at the end and one in the isolated view. This is not validation of 100 unique asset packs.

tests/bench.js and tests/costs are historical diagnostics against archive/Halflight-Studio-3.0.html. The script depended on a local WebKitGTK host with a send callback. It is included for method inspection, not as a portable test runner. Software rendering with warmed caches took median 8 ms for one versus 52 ms for all six at 480 × 288 and 23 versus 162.5 ms at 960 × 576. Each comparison used 48 samples per policy. Those are pose and drawing costs, excluding input, physics and presentation. Do not present them as device frame rates.

## Acceptance after the redesign

1. Verify a fresh load opens a single centred object. Check the exact six visible regions in EXECUTION.md and compare icon shapes against the two positive references. No old branding, numbering or indicators anywhere in the visible UI.
2. Make two passes per object. Inspect appearance at both endpoints and mid-gesture, then retest mechanics after fixes. Exercise all three speeds, cancellation, reversal, repeated grip, touch, mouse and keyboard in both views. Record failures and retests.
3. Validate short click, drag, scroll, cancelled gesture, tap alternative, independent simultaneous touches and state preservation through both transitions. Check that releasing a drag never opens a tile by mistake.
4. Test wrapping, direct links, browser Back/Forward, native and fallback fullscreen, Escape, focus restoration, zoom, contrast, reduced motion, VoiceOver and TalkBack.
5. Check desktop, tablet, small phone and landscape layouts, real iOS Safari and Android Chrome. Test 7, 10, 50, 100 and 500 entries, reorder and insert at the front, then repeat with distinct artwork. Track input latency, dropped frames, decoding, retained surfaces and memory after repeated long scrolls. Document untested cases. No real-device assurance has been established.
6. Disconnect the network and reopen the standalone export. Check embedded fonts, assets and licences, unique titles and silent operation. No remote fonts or runtime requests.

## Research links

- [Live toggle gallery comparison](https://www.exodeui.com/exode-galleries/toggles/)
- [W3C switch semantics](https://www.w3.org/WAI/ARIA/apg/patterns/switch/)
- [W3C alternatives to dragging](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements)
- [Touch action](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/touch-action)
- [Viewport observation](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API)
- [Canvas performance](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Optimizing_canvas)
- [Frame inspection](https://developer.chrome.com/docs/devtools/performance/reference)
