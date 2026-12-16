# Execution plan after approval

## 1. Brand first

Develop three materially different concepts and compare each at actual header size, in monochrome, on light and dark artwork and at favicon scale.

- Editorial lettering with the switch built into the “On” letterforms.
- Physical switch symbol with a restrained custom wordmark.
- Compact TMO monogram that incorporates the on/off mechanism.

Show the options together with a recommended direction. Do not claim a selection on the owner's behalf. Build the chosen direction into a primary wordmark, symbol, horizontal and compact lockups, light/dark/one-colour versions, custom spacing, clear space, minimum sizes, colour tokens, type hierarchy, icon family, motion rules, favicon, application icons and social sharing artwork. Supply editable SVG, transparent PNGs, vector master, guidelines PDF and font licence records. Verify legibility, rights to redistribute and offline embedding. A subtle responsive mark is optional. No opening animation or loader yet.

Provisional copy for metadata or brand materials only — “Toggles you can’t keep your hands off.” Alternatives include “The only toggle collection you’ll ever need.” and “Go on. Flip something.” Neither screen displays a tagline.

## 2. The landing view

Fill the viewport with one object's environment. Centre the actual visible object using its bounds and optical offsets. Reserve equal clearance for the side controls and account for maximum motion, small screens and safe areas. The lamp cable reaches the upper edge. Keep shadows and the fan tassel intact. Proposed first object is Paper Valley.

| Location | Only visible content |
| --- | --- |
| Top left | Finished Turn Me On logo |
| Top right | All toggles and a four-corner fullscreen button matching references/fullscreen.webp |
| Left and right at vertical centre | One thin circular arrow per side, split the pair in references/side-arrows.webp |
| Centre | One live toggle |
| Bottom left | Only that toggle’s name in its individual typeface |
| Bottom right | One compact button cycling 1× → 0.5× → 0.25× → 1× |

No instructions, theme indicator, caption, count, pagination, secondary label, gallery header or extra buttons. Keep necessary descriptions available to assistive technology. Preserve contrast against each object's light and dark states.

Suggested behaviour — arrow keys and swipes on empty space browse cyclically. Object gestures never navigate. Apply speed to physics, lighting and secondary motion together. Keep direct manipulation responsive at every speed. Request native fullscreen on user activation where supported. Hide chrome and provide Escape, F and a background tap to exit. Synchronise native exits and support an immersive fallback where native fullscreen is unavailable.

## 3. Individual title art direction

Candidates only. They are not the approved or included brand font set. Check licensing and character coverage before embedding. Tune each title’s optical size, weight, spacing and baseline. Keep one consistent anchor. Require distinct title families for future additions.

| Toggle | Candidate | Gesture and acceptance check |
| --- | --- | --- |
| Paper Valley | Fraunces | Slide and reverse at sunset. Cabin, lake and shadows follow the sun. |
| Pull Cord | Space Grotesk | Pull diagonally. One actuation, fixed anchor, independent shade and brass recoil. |
| Split Flap | Oswald | Swipe over the hinge. At quarter speed the cards land sequentially without ghost type. |
| Living Tide | Cormorant Garamond | Lift or lower the waterline. Waves, reflections and tentacles lag and settle. |
| Aperture | IBM Plex Mono | Turn through detents and angular wrap. Nine blades and exposure stay continuous. |
| Moonfold | Shippori Mincho | Reverse mid-fold. Artwork follows ribs, pivot stays attached and tassel settles separately. |

## 4. All toggles

Full-page scrollable grid, never a modal. Four equal columns, flush edges, contiguous environments, no gutters or card borders. With six entries the second row starts with two. Append entries in order indefinitely without fake placeholders. No logo, header, title, back button, close button, expand symbol, numbers, labels, fixed toolbar, search, filter or footer. Only the interactive objects and their environments.

Four across is the explicit requirement. Two columns on narrow phones was suggested but has not been approved. Preserve four by default and flag any usability issue before changing this. Keep controls operable with accessible equivalents.

### Proposed input contract to test

The owner wants both live interaction and click-to-enlarge. A short click or tap anywhere in a cell, including on the object, opens that exact item in the hero. A deliberate drag on its mechanism operates it in place. Start with the existing mouse and touch movement thresholds and tune on devices. Record the pointer and starting pose on press. Once a drag wins, suppress its release click. Cancel cleanly on lost capture, scroll, blur or pointer cancellation. Allow normal vertical scrolling outside deliberate grab regions. Hover can shift material highlights. Never navigate merely on hover.

Give keyboard users a focusable per-item open action and a separate switch action with a stable accessible label and checked state. Supply a non-drag path to operate the switch in hero view. For future click-only mechanisms, consider tapping the object to operate and the surrounding environment to open. This exception is provisional. Test discoverability first. Escape or browser Back from the grid should restore the originating hero without any visible grid button.

## 5. Continuity and growth

Animate the selected object between its true cell and centred bounds. Place the originating row in view before shrinking to it. Enlarge from that position on selection. Maintain the same live controller, motion and per-object state. Crossfade surrounding light and move neighbouring hero objects horizontally in the requested direction. Handle reversals and rapid taps. With reduced motion, switch views directly. No interim loaders.

Use permanent slugs and one ordered catalogue for links, navigation and the grid. Suggested routes are root for hero, #/toggle/<slug> for direct access and #/all for the collection. Replace adjacent hero history entries so Back behaves predictably. Test direct entry, refresh and browser history. The existing route code assumes the grid is home and must be revised.

For production, one folder per creation should contain metadata, name and title font, accessible state semantics, gesture regions, physical bounds, materials, rendering and simulation code, plus tests. Generate a validated catalogue on build. Reject duplicate slugs and missing assets. Keep per-item logic independent of list position. Load nearby assets on demand and retain a separate embedded offline export. Do not set up publication without authorisation.

## 6. Delivery

After execution is authorised, deliver the approved brand kit, new standalone HTML, editable sources, checksums and a concise QA report with screenshots, known gaps and device coverage. Keep the original build unchanged. The loader is a later design task.
