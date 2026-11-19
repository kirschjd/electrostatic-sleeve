# TODO

Tags: `[claude]` Claude alone · `[remote]` needs John, phone is enough · `[home]` John at the Mac Mini or the bench.

- [ ] [remote] Say which brand of green TPU it is (Bambu TPU 95A, 95A HF, or other). blocks: material numbers in the simulator
- [ ] [claude] Simulator: involute geometry, then calibrate against the old involute sheath and the composite. blocks: using the simulator for design
- [ ] [home] First wrap test on the lean 3-line double, unpowered steps (docs/WRAP.md). blocks: knowing whether the film layout works
- [ ] [home] Photo or part number of the high-voltage kit, including any current rating. blocks: the powered steps of the wrap test
- [ ] [home] (later) Hanging-weight test on both 3-line prints: base clamped at a table edge with the tube lying flat, hang 250 g, 500 g, 1 kg (water bottles work) from the top ring, photo of the drop against a ruler at each. Removes the hand-push offset. blocks: final simulator calibration
- [x] [home] Force-meter push test on the lean 3-line braid (sim/README.md: force at 10, 20, 40 mm sideways at the top). Predicted: 1.5 / 3.0 / 6.0 N at 10 / 20 / 40 mm (sim/README.md). blocks: calibrating the simulator
- [ ] [home] When the lean 3-line double finishes (about 7 pm Nov 18): photo, and the same force test as the braid. Predicted: 0.4 / 0.8 / 1.6 N at 10 / 20 / 40 mm (sim/README.md).
- [ ] [home] Calibration numbers with the force meter, once the approach is agreed: sideways push to bend each existing print (involute sheath, solid sponge, composite) by a set amount. blocks: trusting the simulator
- [ ] [remote] Say what blades are on hand (utility-knife blades assumed) and how wide the first ribbon should be (10 mm drawn). blocks: printing the slitter
- [ ] [home] Weigh a measured piece of film (1 m x 0.5 m: about 17 g at 25 µm, about 8 g at 12 µm). blocks: choosing a higher-voltage supply
- [ ] [home] Read or photograph the markings on the high-voltage kit (part number, current rating).
- [ ] [remote] Review the test flange (models/skeleton_twolayer.scad, flange = true; docs/img/flange_iso.png): printed with the tube, 2 mm TPU disc out to 58 mm radius, 3 M6 screw tabs at 120 degrees, 2 belt-loop film anchors (closed 12 x 2 mm window along the circumference; ribbon goes through, folds back over a bare contact wire, taped to itself). Adds roughly 25 g and an hour of printing (Claude's estimate, not sliced).
- [ ] [claude] Future: on the top ring, a push tab and a pull loop for force tests (John, Nov 19), alongside the base flange. Needed before the hanging-weight test.

