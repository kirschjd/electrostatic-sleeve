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
