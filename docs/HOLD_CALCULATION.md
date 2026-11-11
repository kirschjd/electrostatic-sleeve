# Phase 1: hold calculation (Nov 11 2026)

Script: `tools/hold_model.py`. Rerun it after changing any input.

## Verdict

**Not killed.** The clamping force the goal needs is small next to what the film has already shown. The calculation does **not** settle whether the sleeve works, because it covers only the tension side of the skin (see "What it does not cover").

## The numbers

Tube 150 x 50 mm held horizontally at one end, 50 g at the tip, sleeve mass estimated at 46 g.

| Quantity | Value |
|---|---|
| Bending moment at the root | 0.11 N·m |
| Total tension the skin must carry | about 2.7 N |
| What John's flat film test held without slipping | 133 to 222 N (30 to 50 lbf over ~6 x 18 in) |
| Clamping shear from that test | at least 1.9 to 3.2 kPa (a lower bound: it never slipped) |
| Clamping shear in ideal theory (1 kV, 25 µm PET, friction 0.3) | 6.8 kPa |

Load passes from one piece of film to the next by clamped shear over an overlap. What matters is **overlap length x number of clamped faces** at each hand-over:

| Clamping strength assumed | Overlap x faces for a safety margin of 2 |
|---|---|
| John's test, low end | 57 mm |
| John's test, high end | 34 mm |
| Ideal theory | 16 mm |

So a design with, say, 20 mm overlaps shared by 2 to 4 faces holds the goal on already-observed clamping. Short overlaps with a single face (5 to 10 mm) do not, unless the clamping is well above the observed lower bound.

## What this means for the layout (input to phase 2)

- Long overlaps are cheap strength. A ribbon that overlaps itself along its length gets them for free *(inferred)*.
- The tip load scales directly with overlap x faces, so the 50 g draft is reasonable and could rise.
- Twenty layers are not needed for strength. A few well-overlapped faces are enough on paper, which would cut assembly work.

## What it does not cover

1. **The compression side.** The bottom of a bent tube is pushed, and film cannot be pushed without wrinkling. Something must carry compression: the clamped stack's own stiffness, the wall's curvature, or printed structure. This depends on the layout and is the main open question for phase 2.
2. **How the sleeve bends when off.** A closed film tube kinks instead of bending smoothly. The layout has to let pieces slide.
3. **Real contact.** Air gaps and wrinkles cut clamping far below ideal theory. John's test already includes them for flat film; a curved sleeve may be worse.
4. **Film facts.** The film's material and thickness are unknown; thinner film clamps harder at the same voltage.

Inputs that are guesses: friction 0.3, 30 g for structure, 25 µm PET film. The supply is 1 kV (John, Nov 11); the first version of this page assumed 2 kV.
