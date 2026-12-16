# Current plan · Turn Me On

**Checkpoint, 16 December 2026.** Brand choice and responsive layout decisions are settled. The phone preview is interactive. The original playable build still opens on its grid. The desktop review is an artwork study. No single production build combines them yet.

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
