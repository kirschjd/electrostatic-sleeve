# Wrapping the film

## First wrap test (agreed Nov 19 2026, John)

The skeletons are good enough to wrap now. Calibration can wait.

| | |
|---|---|
| Questions | 1. Is wrapping easy or a pain? 2. Does the ribbon crumple under the easy hand bends? 3. Does it follow the curve, or spread and expose skeleton? 4. How does the clamping do? |
| Skeleton | The lean 3-line **double**. Its outer layer, which the film touches, is clean, and it bends more easily than the braid. Same outer layer as the braid, so the braid can be wrapped second if wanted. |
| Film | Two ribbons, A and B, 10 mm wide, 3.0 m each, cut along the roll. For a first feel, cut against a straightedge with a sharp knife; the slitter jig is not printed yet. Mark which side is metal on each. |
| Unpowered steps | 1. Tape A's tail at the base, metal side out, and wrap it up the tube, turns edge to edge or overlapping 1 to 2 mm. Tape the end at the top ring. 2. Wrap B over A, metal side out, starting half a ribbon higher so it covers A's seams. Tape. 3. Time both wraps. 4. Bend by hand to about 30 degrees each way. Photos of the inside and the outside of the bend. 5. Multimeter between A and B: must read open (no short) before any power. |
| Powered steps | Only once the high-voltage kit is identified (safety rule). A 1 kV between A and B. Watch for arcing; it should die down. B Pull gently on a free ribbon end with power off, then on: does it grip harder? C Bend and release, off and on: does it hold the pose? |
| Claude's predictions | Wrapping: fiddly but doable, 20 to 40 minutes for both ribbons; the hard part is keeping turns even while holding tension. Bending: the simulator says the arc tips bunch about 3 % on the inside and spread about 3 % on the outside at 30 degrees, so expect small wrinkles inside and narrow gaps between A's turns outside, covered by B. Clamping: a turn should grip noticeably harder when powered (test B). The tube as a whole will **not** feel stiffer (test C): at about 0.5 kPa the film adds roughly 0.1 N at the tip per clamped layer, against about 5 N for this skeleton. |
| Cost | About 1 to 1.5 hours of John's time, about 6 m of film, no printing. |
| Kills or redirects | Wrapping takes far longer than an hour or cannot be kept even: the assembly method needs a jig before anything else. Ribbon crumples or gaps open wide at 30 degrees: the film layout needs rethinking before more skeleton work. |

**The important caveat for question 4:** these skeletons are about 50 times stiffer than what the film clutch can hold on the clamping measured so far. That is a design-level mismatch, not a test problem: either the skeleton must get much softer, or the clutch much stronger (more layers, higher voltage, wider tube). The powered test will show the film gripping itself; it cannot show the sleeve holding a pose.


Proposed by Claude in answer to John's questions. Nothing here is tried. The names one-film and two-film are defined in `CLAUDE.md`.

## Cutting the ribbon: slitter jig

Model: `models/film_slitter.scad`. Not printed.

![Film slitter](img/film_slitter.png)

- A block with a thin slot. The film is pulled through the slot past fixed blades.
- The film's edge runs along the closed end of the slot. **Ribbon width is set by the spacing between blades**, so ribbons cut between two blades come out the same width even if the film wanders.
- Three blades at 10 mm as drawn: two exact ribbons per pull, plus one from the edge.
- Blades are **assumed** to be standard utility-knife blades; John has not said what he has.
- The open side of the slot lets the rest of the 1 m sheet pass by. Ears at each end are for clamping it to a table.
- Prints lying on its flat side in PLA or PETG, no supports.
- Unknown: whether film this thin feeds cleanly or bunches against the closed end. That is what a first try is for.
- Sharp: the blades stand proud of the top.

One course of 10 mm ribbon on an 80 mm tube, 150 mm long, needs about 3.8 m of ribbon.

## Wrapping pattern

A tennis-grip wrap (each turn partly over the last) is the right motion, with one catch: **a ribbon overlapping itself does nothing electrically**, because both faces are the same polarity. Clamping only happens where an A ribbon lies on a B ribbon.

| Method | How | For | Against |
|---|---|---|---|
| **One ribbon per course** (suggested first) | Wrap ribbon A along the tube, turns edge to edge or overlapping a millimetre or two. Then wrap ribbon B over it, shifted half a ribbon so it covers A's seams. Repeat A, B for more courses | One ribbon in the hand at a time. Small self-overlap means no gap to judge | A slight self-overlap is wasted area |
| Two ribbons together | Hold A and B side by side, half a width apart, and wrap both at once like a two-colour barber pole | One pass makes two courses | Two ribbons to tension and steer at once |

All ribbons go on metal side out (one-film).

## Holding the ends without glue

- **Start:** lay the tail along the tube and wrap the first turn over it, as with grip tape. Friction locks it once there is tension.
- **Finish:** a band over the last turn: an elastic band, or a printed snap ring. This is what the finishing collar on a racket grip does.
- **Electrical contact:** leave each ribbon's starting tail showing at the root, A tails under one band and B tails under another, each band pressing a bare wire or foil strip onto the metal side.
- Removable tape is a fallback for either end.
- Not solved: the gyroid core has no solid ends, so the root clamp for the tests has to grip an open foam. To be designed once the sample shows how firm the foam is.
