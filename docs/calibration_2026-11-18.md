# Calibration against the first push tests (Nov 18 2026)

Sideways push at the top of the lean 3-line prints, simulated the same way as John's hand test. Cases: base = TPU 9.5 MPa, layers joined only where nodes lie within 0.9 mm; stiffTPU = 26 MPa; joints = layers joined over a wider zone (within 1.6 mm); both = the two together.

| Design | Case | 10 mm (N) | 20 mm (N) | 30 mm (N) | Measured |
|---|---|---|---|---|---|
| braid | base | 1.85 | 3.99 | 6.43 | 15 |
| braid | stiffTPU | 5.07 | 10.93 | 17.61 | 15 |
| braid | joints | 3.22 | 6.67 | 10.59 | 15 |
| braid | both | 8.80 | 18.26 | 28.99 | 15 |
| double | base | 0.49 | 1.06 | 1.71 | 5 / 7 / 9 |
| double | stiffTPU | 1.35 | 2.91 | 4.68 | 5 / 7 / 9 |
| double | joints | 0.64 | 1.40 | 2.34 | 5 / 7 / 9 |
| double | both | 1.76 | 3.84 | 6.40 | 5 / 7 / 9 |

## Reading

- No single change explains the gap; the two together come closest.
- **Slopes match better than the 10 mm values.** John's double readings rise 2 N per 10 mm (0.20 N/mm from 10 to 30 mm). The "both" case rises 0.23 N/mm. But the measured values also carry about 3 N that the simulator does not have at all, which looks like an offset in the hand test (meter zero, the hand holding the base, friction) rather than stiffness *(Claude's reading)*.
- With that offset removed, the braid would be about 12 N at 10 mm against 8.8 N in "both": within about 1.4 times.
- Ratio of braid to double at 10 mm: measured about 3, simulated 5 ("both"). The double's inner-layer defects may make it stiffer than its design.

## Tentative calibration

TPU about 26 MPa and fused joints (fuse within 1.6 mm) are the working settings until a cleaner test. To confirm: the hanging-weight test (tube clamped flat, weights hung from the top, drop measured from a photo), which removes the hand-push offset.
