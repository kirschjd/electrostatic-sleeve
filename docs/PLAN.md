# Plan

## Goal

A sleeve that holds a static position, built from a TPU skeleton wrapped in film (reworded Nov 12, decision 16):

1. **Off:** it holds together and carries itself. It droops but does not collapse or shed film, and can be bent by hand without folding.
2. **On:** it resists being moved from wherever it is. Measured as load carried with the clutch on against off.
3. **Buildable:** John can assemble it alone from a written assembly script, and it survives handling.

Flexibility is engineered, not fixed: as much as possible while staying robust, and less if survival needs it. Size for testing: about 80 mm across, 150 mm long. The tests and draft targets are in `TESTS.md`.

The project is done when the full sleeve passes those tests. It can also stop at the end of any phase.

## Phases

Each phase ends in something that stands on its own. John opens each phase. Revised Nov 12.

| # | Phase | Who | Ends with | Status |
|---|---|---|---|---|
| 0 | Restructure | Claude | This repo layout | Done Nov 11 |
| 1 | Hold calculation | Claude | `HOLD_CALCULATION.md` | Done Nov 11; later overtaken by the 0.5 kPa figure and the skeleton |
| 2 | Film layout on paper | Claude, John | `LAYOUTS.md`: a spiral of narrow ribbon, one-film, several courses; needs a skeleton and more voltage to matter | Closed Nov 12 |
| 3 | Skeleton | Claude designs, John prints and tests | A printed TPU skeleton with tests 1 to 7 recorded | **Current.** Bellows, diamond holes, spiral bands and the solid gyroid core rejected. John's composite skeleton (arcs on a sponge ring) is sliced and waiting for his go-ahead to print (`SKELETON.md`) |
| 4 | Wrap | Claude designs the method, John wraps | A wrapped sleeve, tests run with the clutch off | Not opened. First notes and a slitter jig model in `WRAP.md`, at John's request |
| 5 | Power | John | Tests run with the clutch on, at 1 kV and then higher | Not opened |
| 6 | Full goal test | John | All of `TESTS.md` passed | Not opened |

## Where things stand (Nov 12)

Clamping is taken as 0.5 kPa, one-film, at 1 kV (decision 12). The skeleton counts as structure (decision 13). What the film adds, per clamped interface between courses of spiral ribbon, expressed as extra load carried at the tip of a 150 mm tube:

| Tube | Ribbon that passes the bend check | 1 kV | 2 kV | 3 kV |
|---|---|---|---|---|
| 50 mm across | 10 mm | 3 g | 13 g | 29 g |
| 80 mm across | 13 mm | 11 g | 43 g | 97 g |

Higher voltages assume clamping rises with voltage squared and that the film survives; neither is tested, and the film's thickness is unknown. At 50 mm and 1 kV the film adds almost nothing next to a skeleton that carries its own weight.

John agreed on Nov 12 to design the skeleton first and to 80 mm for testing. See `SKELETON.md` and `TESTS.md`.

## Clamping test result (John, Nov 12) and proposed follow-up

Result on a 4 x 4 in pad, approximate: **one-film about 5 N, two-film about 1 N or less.** The pad tended to peel instead of sliding, so these are peel-limited and are lower bounds on shear. Arcing in one-film died down after some time.

| | One-film | Two-film |
|---|---|---|
| Force over the pad | ~5 N | ~1 N or less |
| Per area | ~0.5 kPa | ~0.1 kPa or less |
| Claude's prediction | 2 to 7 kPa | a quarter of one-film |

The ratio matches the prediction; the size is about four times under it, and about four to seven times under the earlier 6 x 18 in test (at least 1.9 to 3.2 kPa). Peeling is the likely reason *(inferred)*: the earlier test was a large sheet pulled in its own plane.

Proposed follow-up, not yet agreed:

| | |
|---|---|
| Question | What does one-film hold in pure sliding, with peeling prevented? |
| How | Lower sheet taped flat to a table. A ruler or stiff strip taped across the full width of the upper sheet's pulled end. Pull along the table with the force meter, low and level. Same 4 x 4 in pad, or a narrower one if it will not slip. No print needed. |
| Prediction (Claude) | Several times the peel figure: 15 to 30 N on the 4 x 4 in pad. |
| Cost | About 15 minutes of John's time. |
| What it decides | Still near 5 N: clamping is about 0.5 kPa and the 50 mm spiral cannot reach the goal at 1 kV with this film. 20 N or more: the earlier numbers stand, and the sleeve needs something to stop its turns peeling. |

## Earlier test card: clamping strength test (run Nov 12)

| | |
|---|---|
| Question | How much shear does the film clutch really hold per area, in each facing? |
| How | A small, measured overlap (suggest 50 x 20 mm) so that it does slip. Pull in the plane of the film with a scale or added weights until it slips. Once one-film, once two-film (names in CLAUDE.md). Note any arcing and whether it dies down. |
| Prediction (Claude) | One-film: 2 to 7 N on that overlap (2 to 7 kPa). Two-film: about a quarter of that. |
| Cost | John's time at the bench; no print. |
| What it decides | Under about 2 kPa one-film: the spiral cannot reach the goal at 50 mm without a dozen courses. Above about 6 kPa: four to six courses are enough. |
| Before powering | Name the supply and its current limit (safety rule in CLAUDE.md). |

## Phase 2 inputs from John (Nov 11)

- Hardest film steps: **cutting precisely**, then aligning and placing. The film is so flexible that the structures fell apart before voltage could be applied.
- John's idea: one continuous TPU structure with film interwoven through it, so the film is always held. One ribbon, or more likely two, instead of many separate strips.
- From phase 1: strength comes from overlap length x clamped faces (about 35 to 60 mm for the goal); the compression side and off-state bending are the open questions each layout must answer.

## Phase 2 method: checking assembly without building it

Proposed by Claude, Nov 11. John is open to other ideas, so treat this as a first version.

A physics simulation of handling thin film (floppy, static-clingy) is not trustworthy enough to be worth building *(Claude's judgement)*. Instead:

1. **Assembly script.** Each candidate design gets a file listing every step in order, using a small fixed vocabulary (cut, place, slide, fold, wind, tape, connect). Each step records: the part, what locates it (a jig feature, or "freehand"), hands needed, whether the film is supported, the alignment it needs, and how many times it repeats.
2. **Score.** A script reads the file and reports: total steps, steps that repeat per layer, freehand steps, steps on unsupported film, steps needing more than two hands, tightest alignment against what the jig can give, and estimated time from standard per-step times (the Design for Assembly method).
3. **Geometry check.** Where a part has to be inserted, a script checks in CAD that it can reach its place without colliding.
4. **Calibrate.** Phase 3 times one real step. That number replaces the standard time, and the score is rerun.

Budget for a passing design *(draft, John to set)*: under 1 hour of assembly, no freehand film steps, nothing needing more than two hands.

The strongest lever is likely the layout itself: a design where the film is **one continuous piece** (a wound or folded strip) has an assembly effort that does not grow with the number of layers *(inferred, to be tested in phase 2)*.
