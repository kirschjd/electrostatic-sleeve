# File sorting: what moved out of ~/Projects/3d-printing (Nov 11 2026)

## What was done

| From 3d-printing | To this repo |
|---|---|
| models/involute_gap_ladder{,_v3,_v5}.scad | models/sheath/ |
| models/spin_plug.scad, models/conductive/clutch_walls.scad | models/fixtures/ |
| models/involute_guide_pair.scad, sheath_confinement.scad, sheath_ring_plate.scad, models/wheel-rigs/ | models/film-era/ |
| matching files in stl/ and sliced/ (38 files, 776 MB) | build/stl/, build/sliced/ (git-ignored) |

Left in 3d-printing: `swap_test.stl` and `swap_test_*.3mf` (no SCAD source exists; the workshop's CLAUDE.md cites them as its hand-swap pipeline test), `3dbenchy*`, `rod-holder/` (John's call, see TODO.md), `genus3_nonagon_octahedron`, `test-cube`.

## The verdicts on the "possibly sleeve" files (from the handoff)

| File(s) | Verdict | Confidence | Evidence |
|---|---|---|---|
| wheel-rigs/ (Sep 28) and sliced wheel_rigs_N8_* (axles, invA, invB, jobA, jobB, v3A) | **Sleeve** (move) | High | They are Rig A (wheel-on-wheel v3) and Rig B (involute wheels) from the Oct 12 project brief; wheel_rigs_N8.scad is a knowledge file in the sleeve project; the Sep 28 to Oct 12 print session printed them for the sleeve. |
| conductive/clutch_walls.scad (Oct 31) and clutch_walls.3mf | **Sleeve** (move) | Medium, a guess | Conductive folder, "clutch" in the name, dated in the TPU tuning week just before the v5 / E7 coupons. Likely a conductive-TPU clutch wall test, groundwork for E7. Source not read (1.1 KB). |
| swap_test_fw.3mf, swap_test_pause.3mf (Nov 2) | **Sleeve** (move) | Medium, a guess | Same day as the v5 / E8 header. The sheath needs a manual material swap for TPU on the P2S; these look like a firmware-change vs pause comparison for that swap. |
| 3dbenchy_tpu_tuned (Oct 30) | Sleeve prep; leave in 3d-printing | Medium | TPU profile tuning before the conductive TPU prints. Useful to any TPU job, so it fits the printing repo. |
| rod-holder/ (Aug to Sep) | John's call | Low | Fold-cycling rig from the Aug "Rope dynamics" chat, i.e. the sleeve's mechanical track, but it predates the sleeve as a named project. |
| genus3_nonagon_octahedron.scad (Sep 30) | **Not sleeve** (leave) | High | No link to any sleeve work. |

Clearly sleeve, already agreed: involute_guide_pair, sheath_confinement, sheath_ring_plate, involute_gap_ladder (all versions), spin_plug, and the v5_3line and v5_coupons sliced files.

Missing from disk: involute_gap_ladder v2 and v4 sources (only in the claude.ai project).
