# Experiments

Two numbering schemes exist. The Oct 12 brief used E1 to E5 for the film-rig plan. Around Oct 21 a new E-series started for the printed sheath (the "E1 upgraded conversation" chats in the claude.ai project, which could not be read for this handoff). **GAP** marks what is unknown; *(inferred)* marks a guess. John should correct this table first.

## Template (from experiment_protocol.md)

Mode · run type (characterization / proof of concept / shakedown) · goal · hypothesis · setup · checklist of steps · measurements · pass/fail criteria · result · next step.

## Printed-sheath series (current)

| ID | Goal | Setup | Result | Status |
|---|---|---|---|---|
| E0 | Can the involute monolithic sheath print at all? | involute_monolithic_bare.scad, single material, 50 mm section | **GAP** (outcome not recorded; the work moved on to v2, so likely printable) | Done *(inferred)* |
| E1 to E5 | **GAP**: defined in the "E1 upgraded conversation" chats. Likely candidates *(inferred)*: gap ladder P1/ties, v3 PLA shape + colour switch, latex spin-coating, TPU tuning, filament swap test | | | **GAP** |
| E6 | How tall can unsupported TPU walls go? | Ladder prints | Walls degrade by ~6 cm; keep tab rows ≤ 10 mm apart | Done |
| E7 | Clamping force per area of latex-coated conductive TPU | Four upright coupons (insulating foot + conductive blade, 20 × 40 mm), coated with the v5 sheath | **GAP** | Printed Nov 2; result unknown |
| E8 | First two-material sheath print | involute_gap_ladder_v5: gaps 1.0 to ~3 mm, 4 reps, 24 plates (12 GND, 12 HV) | **GAP** (sliced files exist; print outcome unknown) | Printed or ready Nov 2 *(inferred)* |
| Gate | Jammed-tube cantilever test | Powered sheath held as cantilever, tip load | | Not started |

## Film-era work (Aug to Oct 12)

| ID | Goal | Result | Status |
|---|---|---|---|
| Clamping shear test (Sep 18) | Does the film clutch hold? | Held; heavy edge arcing. **Numbers never transcribed** | Done, data missing |
| Involute guide pair (Sep 15) | Nest involute plates | Assembly too hard | Done, abandoned |
| Pleated-star sheath | Fold pattern | Creases locally | Done, abandoned |
| Early real-film tests | Zipping | Zipping seen | Done |
| Old E1 | Involute paper twist test | **GAP** | Planned Oct 12; superseded? |
| Old E2 | Rig A v3 dry fit | Rigs printed (Sep 28 to Oct 12); fit result **GAP** | Partly done |
| Old E3 | Lye-etched edge margins (fix arcing) | **GAP** | Planned; superseded by latex? *(inferred)* |
| Old E4 | Zipping on Rig A | **GAP** | Planned |
| Old E5 | Transcribe the Sep 18 clamping numbers | Not done | Open |
