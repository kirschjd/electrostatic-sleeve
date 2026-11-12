# Risks

Every known problem, rated. **Killer** = ends the path if true. **Overcomable** = known kind of fix. **Unknown** = not enough evidence; the plan should resolve these first.

| Risk | Rating | Evidence | Resolved by |
|---|---|---|---|
| Film clamping is too weak to hold the goal tube | Unknown, now the main risk | Two measurements disagree: at least 1.9 to 3.2 kPa (6 x 18 in sheet, never slipped) and about 0.5 kPa (4 x 4 in pad, peeled). At 0.5 kPa the spiral needs about 7 interfaces to hold its own weight and about 23 for 50 g | A sliding test with peeling prevented; the film's thickness |
| Film layers peel apart instead of sliding | Unknown | The 4 x 4 in pad peeled under the force meter (John, Nov 12). Turn edges on the outside of a bent sleeve could lift the same way | The sliding test; a keeper over the turns |
| The compression side of the bent sleeve wrinkles or buckles | Unknown | Film cannot be pushed. Not covered by the phase 1 calculation | Phase 2: each layout must say what carries compression |
| Film assembly is too slow or fiddly for one person | Unknown, the main risk | Involute guide pair (Sep 15): assembly too hard. John: precise cutting was hardest, then aligning and placing; structures fell apart before voltage could be applied | Phases 2 and 3 |
| The sleeve is not limp when off, or creases | Unknown | The pleated-star sheath creased locally (~Sep 28) | Phase 2 layout choice, phase 5 |
| Arcing between film layers | Overcomable, observed once | One-film arcs at first, then the arcing dies down (John, Nov 12). Likely the arcs burn the metal back from the edges *(inferred)*. Not yet known how much clamping area that costs | Watch it again on the next powered test |
| No soft core design that is limp, round and does not kink at 45 degrees | Unknown | The film collapses without internal support (John). John's idea: a flexible TPU tube, maybe with holes. Candidates *(Claude, unchecked)*: TPU tube with a diamond pattern of holes, TPU bellows, or a corrugated hose. A plain thin tube is expected to kink | Spiral hand test on any flexible hose first; then a core design |
| Wiring high voltage and ground to many layers | Unknown | Rigs used bus wires; never tested at full layer count | Phase 2 (it is part of the assembly script) |
| High-voltage safety at the bench | Overcomable | Supply is a 5 V to 1 kV transformer kit (John); part number and current limit unknown | Named in each powered test before it runs |
| Conductive TPU as the clutch surface | Killer for that path | Weak clamping on TPU (John). Expected: the surface is rough and the coating thick *(inferred)* | Closed: decision 4 |
| Two-material TPU print quality | Overcomable but too costly | A quarter of arcs failed, stringing; dozens of iterations expected | Closed: decision 4 |
| Bending needs narrow film, strength needs wide overlap | Unknown; a possible killer for the goal as drafted | `bend_check.py`: only ribbon about 10 mm wide bends 45 degrees without kinking. `LAYOUTS.md`: 10 mm of overlap holds the sleeve's own weight on observed clamping, not 50 g | Measure real clamping shear on a small flat coupon; or change tube diameter, tip load or bend angle |
| Winding a narrow spiral is too hard to assemble | Unknown, leaning killer by hand | Scored outside the budget. Strength on observed clamping needs 8 to 12 courses of about 15 turns each | A winding jig, a wider tube, or higher measured clamping |
