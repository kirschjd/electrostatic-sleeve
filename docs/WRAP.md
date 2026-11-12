# Wrapping the film (first notes, Nov 12 2026)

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
