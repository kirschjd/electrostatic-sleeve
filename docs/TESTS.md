# Test specs

One set of tests, run the same way on three builds so the numbers compare directly:

| Build | What it is |
|---|---|
| **Bare** | The TPU skeleton alone |
| **Wrapped, off** | Skeleton plus film, no voltage |
| **Wrapped, on** | Skeleton plus film, clutch powered |

## Setup common to all tests

- The root end is held in a clamp at a table edge with the tube sticking out level. *(Fixture not designed yet.)*
- A ruler or grid stands behind the tube. **Each reading is a phone photo taken square-on.** John sends the photo with a line of description; Claude reads the numbers off it and fills in `tests/results.md`.
- Loads are small known weights hung from the tip (coins, washers, a bag of water). The force meter is used where a pull is needed.
- Tests run in the order below. Folding comes last because it may damage the part.

## The tests

| # | Test | How | Record |
|---|---|---|---|
| 1 | **Droop** | Tube level in the clamp, nothing on it | Tip drop in mm |
| 2 | **Load** | Hang 10, 20, 50, 100, 200 g at the tip in turn. Stop if it folds | Tip drop at each weight; whether it returns when unloaded |
| 3 | **Flexibility** | Pull the tip sideways with the force meter until the tip has turned 45 degrees | Force at 45 degrees; photo of the bent shape (smooth curve or a sharp corner?) |
| 4 | **Spring-back** | From 45 degrees, let go | Angle it settles at after 10 seconds |
| 5 | **Squeeze** | Press across the middle of the tube with the force meter | Force to flatten it by about 10 mm; does it pop back round |
| 6 | **Cycling** | Bend to 45 degrees and back, 20 times, in two directions | Anything that moved, loosened, creased or cracked |
| 7 | **Fold** | Keep bending past 45 degrees until it folds or reaches 90 | Angle at the fold; whether it recovers |

Extra tests for the wrapped builds only:

| # | Test | How | Record |
|---|---|---|---|
| 8 | **Wrap survives** | After tests 3 and 6, look at the film | Turns shifted, creased, torn or unwound |
| 9 | **Electrical check** | Before power: multimeter between A and B. On power-up: watch for arcing | Open or shorted; how long arcing takes to die down |
| 10 | **Hold a pose** (on) | Bend to 45 degrees by hand, switch on, let go | Angle after 10 seconds and after 1 minute, compared with test 4 |
| 11 | **Load, on against off** | Test 2 with the clutch on, then off | The headline number: tip drop on against off at each weight |

## What counts as good

Draft targets, Claude's, for John to change. They are a starting line, not a specification.

| Test | Bare skeleton | Full sleeve |
|---|---|---|
| Droop | Under 30 mm | Does not fall apart or shed film when off |
| Flexibility | Reaches 45 degrees as a smooth curve, under 3 N at the tip | Still reaches 45 degrees when off |
| Spring-back | Recorded, no target yet | On: stays within 10 degrees of where it was put |
| Squeeze | Pops back round | Same |
| Cycling | No damage after 20 cycles | Wrap still in place |
| Fold | No fold before 60 degrees | Same |
| Load, on against off | n/a | On carries clearly more than off: at least twice the weight for the same tip drop |

Flexibility is a number to engineer, not a fixed requirement (decision 16). If the sleeve has to be stiffer to survive, the flexibility target moves.
