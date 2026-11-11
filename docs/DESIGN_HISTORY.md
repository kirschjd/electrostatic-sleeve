# Design history

Dated decisions with the reason behind each. *(inferred)* marks a date or reason reconstructed rather than read directly.

| Date (2026) | Decision | Why |
|---|---|---|
| Aug 10 | Arm architecture set: everting vine robot + electrostatic jamming sheath; four sub-projects (sheath, head, spool base, control). Two experimental tracks: electrical (jamming) and mechanical (fold cycling). | From the "Rope dynamics with dual motors" chat. Pneumatics rejected. |
| Aug | Dielectric ranking by μ·εr: PET first, PVDF as upgrade, PTFE and nylon out. Emergency-blanket metallized PET as cheap stock. | Clamping scales with friction × permittivity. |
| Aug to Sep | Rod holder printed for the fold-cycling rig; pencil-eraser abrasion check on metallized PET. | Mechanical track: does the film survive repeated folding? |
| Sep 11 | Literature pass; steel wool rejected; helically wound strip recommended. | "electrostatic clutches" chat. |
| Sep 15 | Involute guide pair printed. Assembly too hard. | First try at involute-nested plates. |
| Sep 18 | Clamping shear test on film: worked, heavy edge arcing. Numbers never transcribed. sheath_confinement and sheath_ring_plate printed. | Proof that the clutch holds; arcing points at edge margins. |
| ~Sep 28 | Pleated-star sheath creases locally; moved to bias-ply ribbon lacing idea; annulus confinement (convoluted conduit or rings) for preload. Mode system and experiment protocol written. | "Electrostatic sleeve test frame design" chat. |
| Sep 28 to Oct 12 | Two film rigs on a shared octagonal axle (L = 150): Rig A wheel-on-wheel v3 (radial plates, offset-slot HV pair ~1.2°, gear-trench bus wires); Rig B involute wheels with arc-cut plates (a = 22, r 26 to 56, N = 8+8). Printed on the Mac Mini. | Compare radial vs involute plate stacks with real Kapton film. |
| Oct 12 | project_brief.md written as single source of truth; dedicated claude.ai project created. | Context had sprawled across chats. |
| Oct 12 | Geometry results: involute gap constant; flat radial plate ~25° twist at 1% strain; involute flat pattern overlaps above ~400°. | Twist budget analysis. |
| Oct 12 to 15 | **Pivot to a monolithic printed involute sheath.** Plates are involute helicoids, one 360° turn per L. E0 bare buildability print; v2 adds paired plates (narrow gap inside a pair, wide between) and 0.8 wall. | Hand-laying film plates was the bottleneck; a full turn per L makes bending need ~zero plate stretch; printing gives exact gaps. |
| Oct 15 | Sheath Design Space page: overhang ≤ 45°, slice gap ≥ 0.6 mm, bed 256 mm. True gap = slice gap × cos β, tan β = 2πa/L. | Print constraints became the design constraints. |
| Oct 15 | Gap ladder P1 (a = 12, L = 100, g0 = 0.6, ratio 1.3, 10 steps × 2). | Find the smallest gap the printer holds open. First two runs failed; the ties version reprinted fine after clearing leftover filament. |
| Oct 16 | Ladder v2: breakaway support cage, optional bus rings. | Tall thin TPU walls needed support. |
| Oct 19 | spin_plug: drill-chucked mandrel to spin-drain latex. | Latex coating as the dielectric instead of film. |
| Oct 16 to 20 | Ladder v3: wiring lugs with V-groove wire seats, mesh cage, tab_dz 10. PLA shape test with a colour switch at z = 4.8, ~3.5 h. Bus rings dropped: they need mid-layer material changes, impossible with TPU on the P2S. | Wiring and two-material path. |
| Oct 21 | Ladder v4: GND ring bottom (even plates), HV ring top (odd plates) via 45° ramps; sacrificial mesh cage with necks. Rule: no layer ever needs two materials. | Get wiring without mid-layer swaps. |
| Oct 30 to Nov 2 | TPU tuning (3dbenchy_tpu_tuned), clutch_walls coupon, swap tests (firmware vs pause). *(inferred: prep for two-material TPU)* | Needed before a conductive+insulating sheath print. |
| Nov 2 | Ladder v5 = E8, first two-material sheath print: gaps 1.0 to ~3 mm, 4 reps, 24 plates; four upright coupons as E7 clamping controls, latex-coated in the same session. 0.6 bridged, 0.77 dropped as short risk. | E6 result (TPU walls degrade by ~6 cm) and the ladder results set the range. |
| Nov 11 | Move the project to a Claude Code repo (kirschjd/electrostatic-sleeve). | John's ask: work primarily in Claude Code like gantry and 1001. |
| Nov 11 | **Results recorded from John, replacing the open E7/E8 and Sep 18 gaps.** (1) Clamping: strong on metallized mylar film, weak on conductive TPU. Exact numbers not kept, by John's choice. (2) The two-material TPU sheath print (ladder v5 *(inferred)*, late Oct to early Nov) was a total failure: about a quarter of the arcs failed to print and split in handling, and there was stringing between plates despite the wider gaps. Either would be an electrical failure. Flex and hand-feel of the TPU were good. Cost: ~10 h printer, 3 to 4 h of John's time, ~$10 material. | John judges that fixing it would take dozens of iterations at that cost, too much for a learning print. |
| Nov 11 | rod-holder moved here (models/fixtures/rod-holder). | John: it was built for this project, to test clamping. |
| Nov 11 | Project to be restructured. Recovering the old E1 to E5 definitions and the claude.ai-only files is dropped. | John: the project lacked structure, a clear goal and grounding; the missing records are not worth the effort. |
