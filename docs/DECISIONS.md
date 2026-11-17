# Decisions

Authoritative. Newest at the bottom. All dated 2026.

| # | Date | Decision | Why |
|---|---|---|---|
| 1 | Nov 11 | The goal is a sleeve that holds a static position; the test is in `PLAN.md`. | John: the project never had a clear end point. |
| 2 | Nov 11 | Vine robot parts (eversion, head, spool, control) are parked. The rope display is not part of this project; John may start it himself. | The sleeve has to work first. The display shares almost nothing with it. |
| 3 | Nov 11 | Film does the clamping. The printer makes structure, jigs and fixtures. | Clamping was strong on metallized mylar and weak on conductive TPU. |
| 4 | Nov 11 | The printed TPU sheath is abandoned. | Weak clamping on TPU; the two-material print failed (a quarter of arcs missing, stringing between plates) at ~10 printer hours and 3 to 4 John hours per try. |
| 5 | Nov 11 | The assembly process must be describable in a file and scored before anything is built. | Film assembly difficulty is why the project left film. Going back only works if assembly is solved. |
| 6 | Nov 11 | Gantry-style structure: PLAN, DECISIONS, RISKS, LOG, PARKED. No experiment numbers, no brainstorm/design/experiment modes. | John: the old framework drifted from what he wanted. Risk ratings replace the modes. |
| 7 | Nov 11 | Calculate before building; every physical test has a written prediction, cost and kill result. | Every physical stage ran slower than hoped. |
| 8 | Nov 11 | Old records (earlier experiment definitions, files only in the claude.ai project, exact clamping numbers) are not recovered. | John: not worth the effort after the restructure. |
| 9 | Nov 11 | Every layout is checked bent through 45 degrees as well as straight, asking what each piece of film must do to get there (`tools/bend_check.py`). | John's rule. Film bends across its face but not edgewise; layouts that look fine straight fail when bent. Claude's first three layouts were only checked straight. |
| 10 | Nov 11 | Jelly roll rejected. | John had tested it: it kinks completely, with almost no flex. |
| 11 | Nov 11 | Lengthwise strips (two combs) rejected. | John had tried it: strips on the side of the bend are forced to kink. The calculation agrees: 5 % edge strain for a 20 mm strip, or 50 mm of sideways wander. |
| 12 | Nov 12 | Working clamping strength: about 0.5 kPa, one-film, at 1 kV. Designs must work at that number. | John expects the weak result to hold. The earlier sheet was nearer 9 x 30 in than 6 x 18, which puts that test at 0.8 to 1.3 kPa or more, close to the new figure. |
| 13 | Nov 12 | The TPU skeleton is a structural part of the sleeve and is counted in every calculation. Film adds to what the skeleton already does. | John: the skeleton is needed to build the thing at all and will hold its own shape, with some droop. Claude's calculations had made the film carry everything. |
| 14 | Nov 12 | If more clamping is needed, change the voltage source before changing the film. | John has a large roll of film to use up. |
| 15 | Nov 12 | The aim is an arrangement that is functional, buildable and robust, not one tuned to exact specifications. | John. |
| 16 | Nov 12 | Goal reworded (PLAN.md). "Limp when off" is dropped: off, the sleeve must hold together and carry itself. Flexibility is a quantity to engineer, traded against robustness. | John: limp is inexact; a product that survives matters more than maximum flexibility. |
| 17 | Nov 12 | Test size is about 80 mm across. | John: acceptable, for testing at least. A wider tube roughly triples what each film layer adds. |
| 18 | Nov 12 | One set of test specs (`TESTS.md`), run on the bare skeleton and on the full wrap, off and on. | John: droop, load, flexibility and failure tests, the same for both. |
| 19 | Nov 12 | The skeleton is designed, printed and measured before the film wrap. First shape: single-wall TPU bellows (`SKELETON.md`). | John opened skeleton design. Claude's choice of shape: it lands in the stiffness window and prints as one continuous wall. |
| 20 | Nov 12 | The skeleton's first job is to give the film a surface to wrap around. The bellows is rejected. | John: film cannot wrap around a bellows. Claude had left "how the film sits on it" for later; it comes first. Decision 19's choice of shape is withdrawn. |
| 21 | Nov 12 | Skeleton requirements: (1) it supports film wrapped under tension, which behaves like fabric, so separate supports are enough and a continuous surface is not needed; (2) few printer jumps; (3) no texture on the outside that the film has to follow; (4) the inside of the tube is free to use for support. Diamond holes and spiral bands are rejected. | John: jumps mean stringing and failed prints; surface texture is likely to make wrapping harder; the interior is unused space. |
| 22 | Nov 14 | The infill-only (gyroid) core is rejected. The 50 and 65 mm samples will not be printed. | The 80 mm sample printed cleanly and is sponge-like, but it bends by crumpling at one point instead of curving smoothly, and it is far too stiff. A smooth film cover cannot work over a crumple. |
| 23 | Nov 14 | Skeleton direction: the involute arc geometry from the earlier printed sheath, with every arc turning a full 360 degrees over the length. The tube has a handedness; accepted. | John: it had the kind of bending needed. Each arc passes round both the outside and the inside of the bend, so stretch and compression cancel. He has handled these prints and found the flex good. |
| 24 | Nov 14 | Skeleton layout: a ring of involute arcs outside, a ring of gyroid sponge inside them, a hollow centre, and a flat base. Tuned by number of arcs (support), sponge width and density (stiffness) and hollow size (flexibility). | John's design. Arcs alone are too floppy to hold film; the sponge supports them; the hollow keeps it from being fully stiff; a flat bottom should print better. |
| 25 | Nov 17 | Sponge support is rejected for the skeleton, in any form. | The composite sample printed with minor arc defects and stringing, but it is far too stiff and cannot bend or turn without collapsing (John). Both sponge prints failed the same way. |
| 26 | Nov 17 | Build a simulator to predict tube behaviour before printing. Approach not yet chosen. | John: neither of us has a good intuition for these structures, and each print-and-test round costs hours. |
