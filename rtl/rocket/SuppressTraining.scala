// SuppressTraining.scala
// Design 1 (training suppression)    
//
// WHAT THIS FILE IS
//   Design 1's logic: while the interrupt handler runs, it can still read the branch predictor
//   but cannot train it. Keep the design here so RocketCore.scala and Frontend.scala only
//   need a few lines that connect to it.
//
// WHY IT MATTERS
//   Keeping each design in its own file lets us work in parallel without merge conflicts in the
//   shared Rocket files, and makes each design's hardware easy to point to in the report.
//
// MUST PROVIDE
//   - With suppressTraining on and the handler-active signal high: no updates to the predictor
//     tables (every path that writes the BTB or BHT, from the core and from the frontend).
//   - The return-address stack and branch history keep working as normal (that is Design 2).
//   - No hardware at all when suppressTraining is off (scripts/check-baseline-verilog.sh passes).
//
// DONE WHEN
//   - BPSuppressConfig builds, every benchmark still passes its self-check, and
//     scripts/check_d1.py shows zero table updates while the handler runs (and nonzero on the baseline).
//
// POINTERS
//   - Rocket already blocks BHT updates in one mode (look for force_taken in Frontend.scala).
//   - The BTB is written from the frontend as well as from the core.
//   - Updates can arrive a few cycles after the branch that caused them; check how that lines up
//     with the handler-active signal turning on and off (scripts/check_flag.py).
package freechips.rocketchip.rocket
