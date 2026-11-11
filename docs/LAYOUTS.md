# Phase 2: film layouts compared (Nov 11 2026)

## Result after John's review (same day)

**Jelly roll and two combs are rejected** (decisions 10 and 11); John had already tried both by hand. The comparison below is kept as the record. It checked the layouts straight only, which is why it missed this.

Bent-pose check, tube bent through 45 degrees (`tools/bend_check.py`). "Edge strain" is what the strip's edges must stretch to stay on their path; about 0.5 % is taken as the limit *(Claude's guess)*.

| Strip | Width | Edge strain | Wander if it runs straight | Verdict |
|---|---|---|---|---|
| Lengthwise, outside of the bend | 20 mm | 0.0 % | 0 mm | ok |
| Lengthwise, on the side | 20 mm | 5.2 % | 50 mm | kinks |
| Lengthwise, on the side | 5 mm | 1.3 % | 50 mm | kinks |
| Spiral, 40 mm per turn (the ribbon first proposed) | 60 mm | 7.5 % | 8 mm | kinks |
| Spiral, 20 mm per turn | 20 mm | 1.3 % | 6 mm | kinks |
| Spiral, 10 mm per turn | 10 mm | 0.3 % | 5 mm | ok |
| Spiral, 5 mm per turn | 10 mm | 0.2 % | 5 mm | ok |

**What survives: a tightly wound spiral of narrow ribbon**, about 10 mm wide. Each turn is then nearly a ring; rings tilt and telescope over each other, and no piece of film has to bend edgewise.

**The catch: narrow ribbon limits strength.** Load passes between neighbouring turns over at most one ribbon width, however many layers are stacked. With 10 mm of overlap:

| Clamping assumed | Skin load it can pass | Needed, own weight only | Needed, with 50 g at the tip |
|---|---|---|---|
| John's test, low to high (lower bound) | 19 to 32 N/m | 17 N/m | 55 N/m |
| Ideal theory, 1 kV on 25 µm film | 68 N/m | 17 N/m | 55 N/m |

**Correction (same day):** 10 mm is the ceiling, reached only as the winding gets infinitely tight. The two windings that pass the bend check overlap less: 5 mm (10 mm per turn) or 7.5 mm (5 mm per turn), which passes 10 to 24 N/m on observed clamping and 34 to 51 N/m in ideal theory. The overlap exists when the tube is straight and changes by only about 13 % at a 45 degree bend.

So on the clamping already observed, a spiral that bends cleanly holds at best about its own weight and not the 50 g. It reaches the goal only if real clamping is two to three times the observed lower bound, which is possible but unmeasured. A wider tube helps (80 mm across needs about 21 N/m with the same mass).

### Stacking layers (John, Nov 11) and the film's facing

John's point: more layers (A B A B A B) add strength. That is right when each layer is its own full winding, laid like courses of bricks with the seams staggered: every interface between courses then carries load in parallel. The earlier line "however many layers are stacked" was wrong for this case; it is true only of one pair wound tighter.

Skin load passed, 10 mm ribbon, each course half-covering the seams of the one below (needed: 17 N/m own weight, 55 N/m with 50 g):

| Courses | Observed clamping, bare edges | Observed clamping, 1 mm metal-free edges | Ideal theory, bare edges |
|---|---|---|---|
| 2 | 10 to 16 N/m | 6 to 10 N/m | 34 N/m |
| 4 | 28 to 48 | 17 to 29 | 102 |
| 6 | 47 to 80 | 28 to 48 | 170 |
| 8 | 66 to 112 | 40 to 67 | 238 |
| 12 | 104 to 176 | 63 to 106 | 374 |

Which way the metal faces decides whether stacking is possible:

| Facing | Between the metals | Clamping in theory | Stacks beyond two courses? |
|---|---|---|---|
| **One-film** (all metal the same way) | One film | Full | Yes, but John saw arcing in this arrangement, so edges need treating |
| **Two-film** (A metal in, B metal out; John's fix) | Two films | About a quarter | No: the next interface would be metal against metal, a short |

The "observed clamping" columns above come from John's 30 to 50 lb test, which was one-film.

So a stacked design needs the one-film arrangement plus a cure for the arcing, most likely metal-free edges as John suggests. Open: how to strip the edges of a narrow ribbon without precise handwork, and whether arcing clears itself by burning the metal back.

Eight to twelve courses of about 15 turns each is far too much hand winding. It would need a winding jig, or a wider ribbon than the bend check currently allows.

The assembly problem from the scores below also stands: winding a ribbon under tension scored outside the budget.

---

## Original comparison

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
