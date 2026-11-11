# Phase 2: film layouts compared (Nov 11 2026)

Three ways to arrange the film, each with an assembly script in `assembly/` and scored by `tools/assembly_score.py`. Nothing here has been built. Step times are Claude's guesses until a real step is timed.

All three use two pieces of film, A (high voltage) and B (ground), metal side facing outward on both, wrapped on a soft core that keeps the tube round. All need only two electrical connections, however many layers.

## The layouts

| | Jelly roll | Double helix | Two combs |
|---|---|---|---|
| What it is | Two sheets laid together and rolled up around the core, like a film capacitor | Two 60 mm ribbons wound as interleaved spirals | Two sheets each slit into 8 lengthwise strips that stay joined at the root; comb B turned half a strip so each strip overlaps two of the other comb |
| How it bends when off | Film cannot slide along the length, so it must wrinkle on the inside of the bend. May kink | Turns slide over each other, about 7 mm per turn at a 150 mm bend radius | Strips slide lengthwise freely; they need about 25 mm of spare length |
| What locks it when on | The whole wrinkled stack freezes. Strength not modelled | 40 mm overlaps: margin 1.4 to 2.3 on John's observed clamping | Shear between neighbouring strips over 10 mm overlaps: margin 1.6 to 2.6 on John's observed clamping |
| What carries compression | 4 clamped layers plus the core | 3 layers plus the core | 2 layers plus the core and keeper bands (weakest) |
| Side effects | None known | Bending and twisting are coupled; the spiral can unwind | Many loose strip ends until the keeper bands are on |

## Assembly scores

| | Jelly roll | Double helix | Two combs |
|---|---|---|---|
| Steps (with repeats) | 15 | 14 | 17 |
| Estimated minutes | 13 | 25 | 26 |
| Minutes added per extra layer pair | 0 | 13 | 16 |
| Steps on unsupported film | 0 | 6 | 5 |
| Freehand steps | 0 | 2 | 0 |
| Steps needing three hands | 0 | 4 | 0 |
| Cuts and slits | 4 | 3 | 6 |
| Cut edge that may need treating (m) | 1.4 | 2.9 | 4.8 |
| Inside the budget (60 min, no freehand, no three-hand steps) | Yes | **No** | Yes |

Cutting, John's hardest step, is handled the same way in all three: straight cuts only, made against a printed guide, with 2 to 3 mm of tolerance. No layout needs two pieces to match each other closely.

## Recommendation (Claude's; John chooses)

1. **Drop the double helix.** It is the only one outside the budget: winding a ribbon under tension is a three-hand job on unsupported film, and it adds twist.
2. **Carry two forward: two combs as the main candidate, jelly roll as the baseline to beat.** The jelly roll is by far the easiest to build but may not bend smoothly. The combs have the clearest physics (strips slide freely when off and lock by shear when on) but more handling.
3. **Settle the bending question by hand before printing anything.** Scissor-cut film, no precision, wrapped on any soft cylinder: does each one bend limp and smooth, or kink? About 20 minutes, no cost, no power. This would replace the timed dry run as the first physical step.

## Open items shared by every layout

- **The soft core.** It must be limp, keep the tube round and not crush. A printed TPU coil is the obvious candidate; not designed yet.
- **Cut edges.** Wherever a cut edge of one piece lies on the metal of the other, the two metals are one film thickness apart through air, which will arc at 1 kV *(inferred; matches the edge arcing John saw)*. Options: let the arcs burn the metal back from the edge, as metallized film capacitors do *(inferred, and John's test held despite arcing)*; tape the edges; or rub the metal off a margin. To be settled on the flat coupon.
- **Film facts.** Type and thickness unknown (see `MATERIALS.md`).
