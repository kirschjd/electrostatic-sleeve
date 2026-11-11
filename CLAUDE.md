# Electrostatic Sleeve

Read this file first, every session. Then `TODO.md`, `docs/EXPERIMENTS.md` and `docs/OPEN_QUESTIONS.md`.

Started Nov 11 2026 from a handoff distilled out of the claude.ai project "Electrostatic Sleeve" (project_brief.md, experiment_protocol.md, the SCAD knowledge files), Claude memory, and the Claude Code print sessions on the Mac Mini. Lines marked *(inferred)* are reconstructions; check them with John before relying on them. **GAP** marks a record that is missing.

## What this is

An everting vine-robot arm whose sheath stiffens on command by electrostatic layer jamming. This repo covers the **sheath** (the "electrostatic sleeve"): a tube that is **flexible when off, rigid when on, with no preferred rigid shape**.

The wider arm has four sub-projects: sheath, head, spool base, control. Interconnect (getting HV and ground along an everting tube) has no owner yet.

Go/no-go gate for the whole arm: a **jammed-tube cantilever test** (does a powered sheath hold a useful tip load as a cantilever?).

## Architecture decisions (short; reasons in docs/DESIGN_HISTORY.md)

- Electrostatic jamming, not pneumatic. Pneumatics rejected early.
- C-section (slit) tube so the sheath can open and evert.
- Plates are **involute** sections: neighbour gap = a·Δψ, constant from hub to rim, so plates nest at uniform spacing.
- Since mid-Oct 2026: a **monolithic printed involute sheath** instead of hand-laid film plates.
  - Each plate is an involute helicoid: every slice is the same involute set, rotated. One full 360° turn per length L, so bending needs about zero plate stretch.
  - Printed upright, no supports. Overhang angle β with tan β = 2πa/L must stay ≤ 45°.
  - Material changes only at layer heights: insulating bottom wheel, conductive free length, insulating top flare and wheel. No layer ever needs two materials.
  - The top flare closes gaps at 45° and **must be insulating** or it shorts every plate.
  - Wiring: GND ring at the bottom on even plates, HV ring at the top on odd plates (via 45° ramps).
  - Dielectric = latex coating on the conductive TPU plates, spun on a drill mandrel (spin_plug) to drain excess.
- Earlier film-era rigs (Sep to Oct 12): Kapton aluminized one side, individual plates, metal all facing the same way. Kept as history; not the current path.

## Key parameters and limits

- Printer: Bambu P2S with AMS. Bed 256 mm.
- Materials: conductive TPU (plates), insulating filament (wheels, flare), PLA for shape tests.
- Min printable slice gap: 0.6 mm (warn under 1.0). From the v5 ladder: 0.6 mm bridges; 0.77 mm judged a latex/stringing short risk. Working range about 1.0 to 3 mm.
- True gap = slice gap × cos β.
- Zip pressure ∝ 1/gap², so small gaps matter.
- Unsupported TPU walls degrade by about 6 cm of height: keep support tab rows ≤ 10 mm apart (E6).
- TPU cannot change material mid-layer on the P2S; any two-material print needs a manual (pause or firmware) filament swap at a layer height.
- Geometry reference: a flat radial plate tolerates about 25° of twist at 1% strain; the involute flat pattern overlaps itself above about 400° of twist; length mismatch scales as 2 sin(Φ/2)/Φ.
- Typical v5 parameters: 24 plates (12 GND, 12 HV), 4 reps per gap step. Earlier full-size: a = 22, r1 = 26, R = 56, L = 150.
- Film-era targets: about 20 layers of 25 µm metallized PET at about 2 kV.

## Working conventions (John's)

- **Say the mode explicitly** at the start of any piece of work: brainstorm (theory), putting into practice (design), or experiment.
- **Experiments are defined procedures with checklists**: goal, setup, steps, what to measure, pass/fail, result. Use the template in docs/EXPERIMENTS.md. Run types: characterization, proof of concept, shakedown.
- Pre-CAD checklist before modelling; verify geometry after (intersections, connectivity, manifold, visual check, parameter range).
- **Visuals over prose.** Prefer a picture, a render or a table to paragraphs.
- Pushback welcome. Flag a weak assumption rather than build on it.
- Mark anything inferred as inferred.

## Printing rules

Printing goes through the shared workshop, `~/Projects/3d-printing`. **Read its `CLAUDE.md` before printing**; the pipeline, printer and TPU hand-swap knowledge live there and are not copied here.

- Call its scripts by absolute path, with an explicit output path so nothing lands in the workshop's `stl/` or `sliced/`:
  ```sh
  W=~/Projects/3d-printing
  /Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD -o build/stl/NAME.stl models/sheath/NAME.scad
  $W/scripts/slice.sh "$PWD/build/stl/NAME.stl" "$PWD/build/sliced/NAME.3mf"
  python3 $W/scripts/print.py print "$PWD/build/sliced/NAME.3mf"    # only with John's go-ahead
  ```
- Slice only through `slice.sh`. `AMS_SLOT` accepts a list such as `2,1`; `SWITCH_Z` sets an AMS two-colour layer switch.
- Two TPUs (insulating + conductive) go on the hand-fed external spool with `HANDSWAP_Z`, not `SWITCH_Z`. Ladder v5: insulating 0-4, conductive 4-104, insulating 104-108, so `HANDSWAP_Z=4.2,104.2`, export `part="all"`. A model change at z = H needs swap Z = H + one layer.
- Always ask which filament or colour before printing.
- Never start a print without John's explicit go-ahead, and confirm the plate is clear.
- Textured PEI plate by default.
- Keep SCAD parametric. Change a file in place and rely on git history; no new `_vN` copies (the existing versioned names stay).
- Before any electrical test, remove the sacrificial support cage (it is conductive and shorts everything).

## File layout

Private repo `kirschjd/electrostatic-sleeve`, at `~/Projects/electrostatic-sleeve` on the Mac Mini.

```
electrostatic-sleeve/
  CLAUDE.md
  TODO.md                 tagged tasks ([claude] / [remote] / [home])
  docs/
    DESIGN_HISTORY.md     dated decisions with reasons
    EXPERIMENTS.md        E-series log (goal, setup, result, status)
    OPEN_QUESTIONS.md
    FILE_SORTING.md       how the files were sorted out of 3d-printing on Nov 11
  models/
    sheath/               involute_gap_ladder (v1), _v3, _v5
    fixtures/             spin_plug, clutch_walls
    film-era/             wheel-rigs/, involute_guide_pair, sheath_confinement, sheath_ring_plate
  prints/                 .3mf and a log line for each job actually sent to the printer
  build/                  git-ignored: stl/ and sliced/ working output
```

`build/` holds the STL and sliced files from every sleeve print up to Nov 4 2026, moved over from the workshop. It is not in git (some STLs exceed GitHub's 100 MB limit), so it exists only on the Mac Mini. Most of it regenerates from SCAD, but the parameter variants (`_ties`, `_v5_3line`, `_v5_coupons`), `involute_gap_ladder_uploaded.stl` and the slicer settings inside the `.3mf` files do not regenerate exactly. Do not delete it without asking.

Not on disk yet (only in the claude.ai project): `involute_gap_ladder` v2 and v4, `involute_monolithic_bare.scad` and its v2, `experiment_protocol.md`, `project_brief.md`, `sheath_design_space.html`, `plate_templates.py`. See `TODO.md`.

## Where else context lives

- docs/ in this repo (history, experiments, open questions).
- The claude.ai project "Electrostatic Sleeve" still holds the original brief, protocol, the files listed above and the "E1 upgraded conversation" chats.
- `~/Projects/3d-printing/CLAUDE.md` for everything about the printer and pipeline.
