// PreserveHistRAS.scala
// Design 2 (history and RAS preservation)    
//
// WHAT THIS FILE IS
//   Design 2's logic: save the branch history and the return-address stack (RAS) when an
//   interrupt is taken, and put them back when the handler returns. Keep the design here so 
//   RocketCore.scala and Frontend.scala only need a few lines that connect to it.
//
// WHY IT MATTERS
//   The history and RAS are small but the main program depends on them right after the
//   interrupt returns. Restoring them is cheap compared with protecting the whole predictor.
//
// MUST PROVIDE
//   - With preserveHistRAS on: on interrupt entry, a copy of the history and full RAS state;
//     on return, that state restored before the main program's next prediction.
//   - The handler still trains the BTB and BHT normally.
//   - No additional hardware at all when preserveHistRAS is off (scripts/check-baseline-verilog.sh passes).
//
// DONE WHEN
//   - BPPreserveConfig builds, every benchmark still passes, and scripts/check_d2.py shows the
//     history and RAS right after each return equal to what was saved.
//
// POINTERS
//   - Both the history and the RAS live inside the BTB module (BTB.scala); the handler-active
//     signal has to reach it from the frontend.
//   - Both are updated speculatively at fetch, so instructions flushed by the interrupt may have
//     changed them before the save. Measure how often that happens before deciding to fix it.
package freechips.rocketchip.rocket
