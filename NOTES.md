# Notes

- Explain JavaScript by comparing it with Python.
- Frame each lesson around: what to understand, then what to ask the AI for.
- "Italy" was listed among cities: ask which Italian city.
- Open decision: a city *inspired by* Sanandaj (hand-picked streets, like Darbast) or one traced from OpenStreetMap. Recommendation: inspired-by first.

## Verified facts about the repo (2026-12-26)
- Works over HTTP; fails from `file://` (CORS).
- Raw WebGL2, no engine library. 95 modules in `game.js`, each marked by a path comment.
- Streets: `NS` and `EW` in `world/plan.js` (game.js, about line 874). All are axis-aligned; most cities are not.
- Changing `fa` updates the map label. Physical plates are pictures in `art/signs.webp`, looked up by their text.
- Moving street `arghavan` from x 75 to 95 rebuilds buildings, but the road goes black: baked light in `light/` no longer fits. Baker is not in the export.
- Car models: Sketchfab authors, CC BY 4.0 or "Free Standard" (credits in game). Rights to the game itself are unknown.
- `window.G` is the live game object, handy in the browser console.
- Exported files are dated 1980, so with plain `python -m http.server` Chrome keeps an old `game.js` even after F5 (reproduced). Use `python serve.py`, which sends `Cache-Control: no-cache`.
- Azadi Square's label is hard-coded in `ui/map.js`; changing `sqRoad.fa` in the plan does not affect it.
