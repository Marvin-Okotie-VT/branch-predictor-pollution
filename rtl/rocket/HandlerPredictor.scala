// HandlerPredictor.scala
// Design 3 (separate handler predictor)  
//
// WHAT THIS FILE IS
//   Design 3's logic: the handler gets its own small predictor and the main program's predictor
//   is left alone while the handler runs. Keep the design here so RocketCore.scala and Frontend.scala 
//   only need a few lines that connect to it.
//
// WHY IT MATTERS
//   This gives the most protection, at the cost of extra hardware. Sweeping its size shows how
//   small the handler's predictor can be and still work, which is the hardware-cost result.
//
// MUST PROVIDE
//   - With handlerBTB set: a second predictor (its size taken from handlerBTB) used for every
//     prediction and update while the handler-active signal is high; the main predictor used
//     otherwise.
//   - The handler's predictor keeps its contents between interrupts.
//   - No hardware at all when handlerBTB is None (scripts/check-baseline-verilog.sh passes).
//
// DONE WHEN
//   - BPSplitConfig builds, every benchmark still passes, and scripts/check_d3.py shows the main
//     predictor gets no updates while the handler runs.
//   - Smaller sizes build from config alone (for the size sweep).
//
// POINTERS
//   - Frontend.scala creates the predictor (the BTB module, which also contains the BHT and RAS);
//     a second instance with its own parameters is the natural starting point.
package freechips.rocketchip.rocket
