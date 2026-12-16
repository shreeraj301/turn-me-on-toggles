# Silent baseline · Source map and provenance

- Exact input: `baseline/Halflight-Studio.html`, 2,395,725 bytes, SHA-256 `cb537be7713aa71ab0498c6a608ca6c737949a463312d1c23c7d80b1825ce22d`.
- The copy in the ZIP was compared byte-for-byte against this retrieved source. The other agent should use this exact baseline, not the original Halflight.html from the first prototype.
- The handoff includes no 3.0 implementation, separately sourced asset masters or unpublished tool output. The baseline is the complete delivered HTML; leave its embedded fonts, assets and attribution intact. No new baseline motion or physical-device review was performed for this package.

## Where to edit in the baseline

Line numbers apply to the original file only. Find the named sections again after editing.

| Area | Navigation |
|---|---|
| UI, responsive and accessibility CSS | Before line 216; semantic switch around 198; stage, gallery and immersive UI are separate controls. |
| Canvas primitives and embedded asset loading | Script starts near 216. Buffered layers, seeded grain and material caching around 226–299. |
| Shared secondary motion | `resetBodies`, `ripple`, `splash`, `bodyTick`, `bodiesMoving` around 302–350. |
| Study renderers | `valley` ≈353, `lamp` ≈462, `flap` ≈515, `jelly` ≈586, `lens` ≈728, `fan` ≈799. |
| Registry and frame lifecycle | `studies` near 925; `prepareLayers`, `size`, `paint`, `wake`, `frame` through ≈1007. |
| State and input | `state`, `toggle`, `point`, pointer capture/move/up and lost-capture handling around 1008–1089. |
| Navigation and startup | `change`, `gallery`, `quiet`, speed, shortcuts, touch navigation, reduced motion and `start` ≈1090–1183. |

The visible controls include normal/half/quarter speed, numbered navigation, arrows, a gallery and a distraction-free view. The primary control is a button with switch semantics. Mechanisms use different drag inputs. Preserve familiar routes unless a measured issue requires a change. The code shows intent, not successful execution: test cancellation/lost capture, layout, touch and frame timing rather than inferring them from these symbols.

