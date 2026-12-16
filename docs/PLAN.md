# Current plan · Turn Me On

**16 December 2026 · Repository continuity.** The project now has one recovery path through [START-HERE](../START-HERE.md), current records, reproducible reference checks and a puwn procedure. No product changes were made.

**Product milestone.** Brand choice and responsive layout decisions are settled. The phone preview is interactive. The original playable build still opens on its grid. The desktop review is an artwork study. No single production build combines them yet.

**Next action** — With the owner's go for integration, reproduce the original build, then create the single-toggle-first shell in a separate editable working copy. Retain the six live controllers and the existing desktop composition. Deliver a standalone HTML for review. The request to store the project on GitHub covers repository continuity. The loader and public deployment remain deferred.

## Decisions that govern the implementation

| Area | Decision |
| --- | --- |
| Home | One optically centred, live object and its edge-to-edge environment. Paper Valley opens the selected preview and is the proposed default. |
| Identity | Kinetic Serif only. Full Turn Me On header on phones and desktop. The compact icon, app icon and favicon always read **On** with the switch inside the O. |
| Desktop | Keep the locked layout. Full logo at top left. All toggles and four-corner fullscreen at top right. A thin circular arrow at each side, vertically centred. Only the individual title at bottom left and speed at bottom right. |
| Phones | Layout C. Swipe empty space to move between objects. No visible browsing arrows. The object owns its own gestures. Keep the full header, title and speed with safe-area clearance. |
| Speed | One button cycles 1× → 0.5× → 0.25× → 1×. No light/dark indicator, captions, counts, pagination or extra copy. |
| Collection | A separate full-screen, edge-to-edge grid. Desktop and landscape phones use four columns. Portrait phones use two. Keep source order, fill from the left and allow natural vertical growth. No visible header, logo, close control, labels, outlines, gutters, extra buttons or fake tiles. |
| Interaction | A short tap anywhere in a cell opens that item. A deliberate mechanism drag operates it in place. Background scrolling must still work. Preserve each switch's independent state through navigation, zoom and rotation. |
| Scope | Keep the original artwork, motion, silent operation and embedded offline export. Preserve desktop. No work on other brand directions. Loader design comes later. |

## Next milestone

1. Reproduce the baseline. Inventory the six mechanisms, gestures and rendered bounds before modifying the shell. Record reference captures at both endpoints.
2. Bring up a fresh single-object view before the first paint. Keep the lamp cable against the top edge and allow for the fan tassel, dynamic shadows, recoil and safe areas. Use the versioned header artwork for dark and light states. Test title spacing individually.
3. Wire cyclic desktop arrows, keyboard navigation and background swipes. Keep each gesture owned by one pointer. Support cancellation, reversal and a tap or keyboard alternative. Apply speed to lighting, mechanics and secondary motion without slowing finger tracking.
4. Add the live gallery. Retain each item's controller and restore the originating row and focus. Test tap versus drag, lost capture, vertical scroll and simultaneous input. Keep the same selected item when rotating. Test repeated transitions and reduced motion.
5. Verify history, fullscreen and growth. Use stable slugs and one ordered catalogue. Test direct entry, refresh, Back and Forward. Request native fullscreen on activation where supported, with an immersive fallback. Synchronize Escape, background exit and browser-native exit.
6. Run the acceptance checks and fix failures. Deliver the integrated offline HTML, editable sources, checksums, screenshots and QA notes with real device coverage clearly distinguished from emulation. Update the log with the next owner decision.

## Session continuity

Read [the current checkpoint](STATE.md), [GitHub procedure](GITHUB.md) and [build instructions](BUILD-AND-QA.md). Use only this public repository. The owner’s puwn instruction closes a checkpoint. Compare branch tips and preserve intervening changes. A new product pass begins when the owner explicitly authorizes integration. The original [execution plan](../handoff/Turn-Me-On-Handoff/EXECUTION.md) supplies implementation detail where it agrees with the [current brief](BRIEF.md).

### Pass 1 · One live homepage

- Freeze reference renders and record endpoint behaviour for the six items. Begin from a copy of handoff/Turn-Me-On-Handoff/source. Keep the unedited baseline and both phone previews for regression comparisons.
- Separate shared controllers and catalogue data from the review shell. Keep the scheduler, asset cache, input geometry, drawing resolution and lighting. Give each item a permanent slug, accessible label, gesture bounds, optical bounds, title face and state. Validate missing assets and repeated slugs.
- Change initial rendering and navigation together so a fresh load never flashes the old grid. Reuse the header and icon artwork. Avoid importing the mobile comparison controls, external light buttons, phone frame, review menus or identity demo into the product.
- Validate desktop first against the locked reference. Then apply C on phones, including 320 px widths, safe areas, landscape and light/dark contrast. Do not let a desktop window resize silently replace desktop arrows with a phone simulator.

### Pass 2 · Gesture and continuity acceptance

| Toggle and slug | Preview title face | Retest before sign-off |
| --- | --- | --- |
| Paper Valley · paper-valley | Fraunces | Reverse the sun at sunset. Cabin, water and shadows track its pose. |
| Pull Cord · pull-cord | Space Grotesk Bold | Pull diagonally for one actuation. Keep the top anchor and separate shade and brass recoil. |
| Split Flap · split-flap | Oswald | Swipe across the hinge. Watch the sequential landing at quarter speed and check for ghost letters. |
| Living Tide · living-tide | Cormorant Garamond Bold Italic | Raise and lower the waterline. Waves, reflections and tentacles settle with lag. |
| Aperture · aperture | DM Mono | Rotate through angular wrap and detents. Preserve nine blades and continuous exposure. |
| Moonfold · moonfold | Lora | Reverse mid-fold. Keep ribs, artwork, pivot and tassel connected. |

Use the same item state in hero and grid. Track pointer identity, starting pose and movement before deciding between an open and a drag. Consume the release after a drag. Cancel cleanly on blur, pointer cancellation or lost capture. Support simultaneous touches on different items. Preserve normal scrolling beyond grip regions and provide separate keyboard open and switch actions.

Animate from the real selected tile to the optical hero bounds. Put the originating row in view on return. Keep each item's pose through rapid forward and reverse taps, reduced motion and rotation. Proposed routes are root, #/toggle/<slug> and #/all. Test invalid slugs, refresh, forward, back, Escape, native exit and the tap-to-exit fallback. Check focus restoration and switch announcements.

### Pass 3 · Scale, offline delivery and review

Test each object at both endpoints and mid-motion with all speeds, tap alternatives, mouse, keyboard and touch. Retest each failure after fixing it. Check zoom, contrast, VoiceOver and TalkBack on supported devices when available. Keep device claims specific.

Exercise 7, 10, 50, 100 and 500 entries. Insert at the front and reorder. Keep state keyed by slug. Measure frame times, decode work, memory retention, input latency and the number of live canvases after deep scrolling. Distinguish repeated fixtures from unique artwork. Limit work to visible and nearby items.

Disconnect the network and reopen the standalone export. Verify initial hero, all gestures, fonts, graphics, licences and silence. Deliver the HTML for owner review with sources, checksums, representative captures, a concise QA log and outstanding limitations. Record exactly what changed in the session log before handing off. Defer loader design and publication to a later owner decision.
