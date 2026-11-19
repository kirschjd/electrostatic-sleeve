# Risks

Every known problem, rated. **Killer** = ends the path if true. **Overcomable** = known kind of fix. **Unknown** = not enough evidence; the plan should resolve these first.

| Risk | Rating | Evidence | Resolved by |
|---|---|---|---|
| Film clamping is too weak to matter next to the skeleton | Unknown, the main risk | Working figure 0.5 kPa (decision 12). On a 50 mm tube at 1 kV each clamped interface adds about 3 g at the tip | More voltage and a wider tube (PLAN.md table); a measured skeleton to compare against |
| More voltage breaks down the film or does not raise clamping as expected | Unknown | Clamping should rise with voltage squared; film thickness unknown, so its voltage limit is unknown | Film thickness; a test at higher voltage before designing around it |
| The skeleton springs back and fights the clutch in a bent pose | Unknown | A skeleton stiff enough to carry itself pushes back when bent *(Claude's reasoning, unmeasured)* | Measure the printed skeleton |
| Film layers peel apart instead of sliding | Unknown | The 4 x 4 in pad peeled under the force meter (John, Nov 12). Turn edges on the outside of a bent sleeve could lift the same way | The sliding test; a keeper over the turns |
| The compression side of the bent sleeve wrinkles or buckles | Unknown | Film cannot be pushed. Not covered by the phase 1 calculation | Phase 2: each layout must say what carries compression |
| Film assembly is too slow or fiddly for one person | Unknown, the main risk | Involute guide pair (Sep 15): assembly too hard. John: precise cutting was hardest, then aligning and placing; structures fell apart before voltage could be applied | Phases 2 and 3 |
| The sleeve is not limp when off, or creases | Unknown | The pleated-star sheath creased locally (~Sep 28) | Phase 2 layout choice, phase 5 |
| Arcing between film layers | Overcomable, observed once | One-film arcs at first, then the arcing dies down (John, Nov 12). Likely the arcs burn the metal back from the edges *(inferred)*. Not yet known how much clamping area that costs | Watch it again on the next powered test |
| The sponge crumples in hinges instead of bending smoothly | Closed: confirmed by two prints | Solid sample accordions; composite cannot bend without collapsing | Decision 25 |
| Design by printing is too slow to converge | Unknown, now the main process risk | Six skeleton shapes tried or rejected in a week; each print round costs hours | A simulator calibrated on the prints already made (decision 26) |
| The involute arc skeleton does not print reliably or does not suit a film wrap | Unknown, now the main design risk | Bends well by hand (John, earlier prints). But a quarter of the arcs failed in the last print, and separate thin arcs mean many jumps per layer. Bellows, diamond holes, spiral bands and the gyroid core are all rejected | A hand wrap on an existing involute print; then a single-material print |
| Wiring high voltage and ground to many layers | Unknown | Rigs used bus wires; never tested at full layer count | Phase 2 (it is part of the assembly script) |
| High-voltage safety at the bench | Overcomable | Supply is a 5 V to 1 kV transformer kit (John); part number and current limit unknown | Named in each powered test before it runs |
| Conductive TPU as the clutch surface | Killer for that path | Weak clamping on TPU (John). Expected: the surface is rough and the coating thick *(inferred)* | Closed: decision 4 |
| Two-material TPU print quality | Overcomable but too costly | A quarter of arcs failed, stringing; dozens of iterations expected | Closed: decision 4 |
| Bending needs narrow film, strength needs wide overlap | Unknown; a possible killer for the goal as drafted | `bend_check.py`: only ribbon about 10 mm wide bends 45 degrees without kinking. `LAYOUTS.md`: 10 mm of overlap holds the sleeve's own weight on observed clamping, not 50 g | Measure real clamping shear on a small flat coupon; or change tube diameter, tip load or bend angle |
| Winding a narrow spiral is too hard to assemble | Unknown, leaning killer by hand | Scored outside the budget. Strength on observed clamping needs 8 to 12 courses of about 15 turns each | A winding jig, a wider tube, or higher measured clamping |
| The simulator's absolute stiffness is off | Overcomable, narrowing | First push tests were 10 to 12 times the base prediction. With TPU at 26 MPa and fused joints, within about 1.5 times of the measured slopes; the hand test seems to carry a ~3 N offset | Hanging-weight test |
| The double's fast-turning inner layer prints poorly at 45 degrees | Overcomable *(inferred)* | Curled edges and strings on the inner layer only (Nov 18 print); the 37 degree layers printed clean | Smaller inner base circle (about 39 degrees) and a cooler nozzle |
| The skeleton is far stiffer than the film clutch can hold | Unknown, possibly a killer for these skeletons | Lean 3-line double needs about 5 N at the tip for 10 mm; one clamped film layer at 0.5 kPa adds about 0.1 N | Much softer skeleton, or a much stronger clutch (more layers, higher voltage, wider tube). The wrap test shows the film side |

