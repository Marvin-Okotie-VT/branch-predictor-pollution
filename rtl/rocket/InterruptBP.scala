// InterruptBP.scala
// Workstream B (RTL flag and measurement)    Owner: ________
// Project background: README.md, "Project context". Read that first.
//
// WHAT THIS FILE IS
//   Our Rocket source file. It holds the switches that turn each design on, and any hardware
//   shared by more than one design. BTB.scala, Frontend.scala and RocketCore.scala use what it defines.
//
// WHY IT MATTERS
//   All three designs live in the same three files. This way we have 
//   one source tree to build the baseline and every design
//
// MUST PROVIDE 
//   - IntBPParams, with one switch per design, all off by default:
//       suppressTraining   Design 1: handler can't train the BTB/BHT
//       preserveHistRAS    Design 2: save/restore branch history and RAS around the handler
//       handlerBTB         Design 3: optional separate predictor for the handler, with its own size
//   - A way for the predictor code to read these switches.
//
// DONE WHEN
//   - Baseline builds and scripts/check-baseline-verilog.sh still passes (switches off = no hardware).
//
package freechips.rocketchip.rocket

case class IntBPParams(
    suppressTraining: Boolean = false,
    preserveHistRAS: Boolean = false,
    handlerBTB: Option[BTBParams] = None,
    // Design 2: true = restore state as of mepc's fetch; false = live copy at the trap
    preserveAtMepc: Boolean = true  
) {
    def enabled: Boolean =
        suppressTraining || preserveHistRAS || handlerBTB.isDefined

    def preserveCkpt: Boolean = preserveHistRAS && preserveAtMepc
}
