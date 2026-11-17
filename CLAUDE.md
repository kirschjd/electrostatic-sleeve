# Electrostatic Sleeve: context for Claude

Read this file first, every session. Then, in order:

1. `docs/PLAN.md`: the goal test, the phases, and the current phase
2. `docs/DECISIONS.md`: what has been decided and why (authoritative)
3. `docs/RISKS.md`: every known problem, rated idea-killer / overcomable / unknown
4. `TODO.md`: tagged tasks

These files are the single source of truth. A decision made in a chat is not real until it is in `docs/DECISIONS.md`.

## The project in one paragraph

John wants a **sleeve that can hold a static position**: a TPU skeleton wrapped in metallized film. Switched off, it holds together, carries itself and can be bent by hand. Switched on, electrostatic clamping between the film layers makes it resist being moved. That is the whole project. The goal is in `docs/PLAN.md` and the tests in `docs/TESTS.md`.

## Boundary

| In scope | Out of scope (see `docs/PARKED.md`) |
|---|---|
| The sleeve and its goal test | Vine robot: eversion, head, spool base, control |
| The film clutch: layout, edges, wiring | Getting power along an everting tube |
| A film assembly process that John can do alone and that a file can describe | A printed TPU sheath (tried, abandoned) |
| Printed structure, jigs and fixtures | The rotating rope display (John's own idea, not this project, not Claude's to work on) |
| Calculations and scripts that check a design before anything is built | |

If work drifts outside the left column, stop and say so.

## Why the project was restructured (Nov 11 2026)

It grew from idea threads into prototype tests into a project, with no single plan. It was slow, the goal was never pinned down, and the last physical test (a two-material TPU print) failed after about 10 printer hours and 3 to 4 of John's. Claude also drifted from what John wanted, numbering experiments E1 to E8 when he just wanted a sleeve that holds a position. The rules below exist to stop each of those from happening again.

## Working rules

- **One phase at a time.** Work only on the current phase in `docs/PLAN.md`. John opens the next phase.
- **Calculate before building.** No part is made until a calculation or script says it should work, and the prediction is written down first.
- **Check the bent pose.** Every layout is checked bent through 45 degrees, not only straight: what must each piece of film do to get there? Film bends across its face but cannot bend edgewise or stretch. Run `tools/bend_check.py`.
- **Ask what John has already tried.** He has tested many layouts by hand. Before proposing one, check `docs/DECISIONS.md` and ask.
- **Assembly is designed, not assumed.** Every design comes with an assembly script (`docs/PLAN.md`, phase 2) that is scored before anything is cut or printed. Film assembly difficulty is what pushed the project off film once already.
- **Every physical test has a budget.** Before John touches anything, write: the question, the predicted result, the cost (printer hours, John hours, dollars), and what result would kill the path. Small coupons before full parts.
- **John's time is the scarce resource.** He does all physical work alone. Batch physical requests. Prefer a change in software to a change at the bench.
- **Failure reports are cheap.** A photo and two lines from John are enough. Claude writes the entry in `docs/LOG.md` and updates `docs/RISKS.md`.
- **No sycophancy, no weeds.** When a problem appears, rate it in `docs/RISKS.md` as idea-killer, overcomable or unknown, with the evidence. Say plainly when an idea looks bad. Do not polish details of a design whose killer risks are still unknown.
- **Plain names.** No experiment numbers, no "modes". Log entries have a date and a sentence saying what was tried.
- **Mark guesses.** Anything not measured or read directly is marked *(inferred)*.
- **Visuals over prose.** Prefer a picture, a render or a table.

## Names

The film is metallized on one side, so two sheets can meet in two ways. Use these names everywhere:

| Name | Arrangement | Notes |
|---|---|---|
| **One-film** | Both sheets metal side facing the same way. One film sits between the two metals | Full clamping. Stacks to any number of layers. John's 30 to 50 lb test was one-film; he also saw arcing in it |
| **Two-film** | Metal sides facing away from each other. Two films sit between the metals | About a quarter of the clamping in theory. One pair only: a third layer would put metal against metal |

## Safety

The clutch runs at about 1 kV (John's supply). Treat every powered test as a high-voltage test: the supply and its current limit are named in the test's write-up before John runs it.

## Printing

Printing goes through the shared workshop, `~/Projects/3d-printing`. **Read its `CLAUDE.md` before printing**; pipeline and printer knowledge live there and are not copied here.

```sh
W=~/Projects/3d-printing
/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD -o build/stl/NAME.stl models/NAME.scad
$W/scripts/slice.sh "$PWD/build/stl/NAME.stl" "$PWD/build/sliced/NAME.3mf"
python3 $W/scripts/print.py print "$PWD/build/sliced/NAME.3mf"    # only with John's go-ahead
```

- Always ask which filament or colour before printing.
- Never start a print without John's explicit go-ahead for that part, and confirm the plate is clear.
- Keep SCAD parametric. Change files in place and rely on git; no `_v2` copies.
- For a job actually printed, commit its `.3mf` and a log line to `prints/`.

## File layout

```
CLAUDE.md
TODO.md
docs/      PLAN, DECISIONS, RISKS, LOG, PARKED, TESTS, SKELETON, WRAP, LAYOUTS, HOLD_CALCULATION, MATERIALS
profiles/  slicer process settings specific to this project
assembly/  one assembly script per candidate layout (scored by tools/assembly_score.py)
models/    SCAD for current work only
tools/     calculation and checking scripts
sim/       the simulator (see sim/README.md)
prints/    .3mf + log line for each job sent to the printer
build/     git-ignored working output
archive/   everything from before the restructure (read-only history)
  docs/    the Nov 11 handoff, old design history and experiment tables
  models/  printed-sheath/ (TPU path), film-era/ (rigs, rod-holder, guides)
  build/   git-ignored: old STL and sliced files, only on the Mac Mini. Do not delete without asking.
```

Nothing in `archive/` is authoritative. Pull a fact out of it into `docs/` only after checking it with John or marking it *(inferred)*.
