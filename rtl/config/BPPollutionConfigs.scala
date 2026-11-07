// BPPollutionConfigs.scala
// Workstream A (build and baseline)    Owner: ________
// Project background: README.md, "Project context". Read that first.
//
// WHAT THIS FILE IS
//   The Chipyard configs for our project. link.sh places this file next
//   to Chipyard's own configs, so it can build on the course's ECE5504RocketConfig.
//
// WHY IT MATTERS
//   The baseline that we report our designs against consists of the
//   course core plus the hardware performance counters, because the counters are how the
//   software measures branch mispredictions. Rocket ships with zero counters by default.
//
// MUST PROVIDE (others depend on this name)
//   - BPBaselineConfig: ECE5504RocketConfig with performance counters enabled.
//   Later, once IntBPParams exists: a way to turn each design on from a config,
//   and one config per design. Those names will be added to the README when they exist.
//
// DONE WHEN
//   - `make CONFIG=BPBaselineConfig` builds a Verilator simulator.
//   - A test program run on it reads a nonzero branch-misprediction counter (coordinate with C).
//
// POINTERS
//   - Check whether ECE5504RocketConfig already enables counters before adding them.
//   - rocket-chip's own config fragments show how a config changes a core parameter.
package chipyard

import org.chipsalliance.cde.config.Config


// leverage ECE5504RocketConfig , to compile run make -C "$HOME/rocket/chipyard/sims/verilator" CONFIG=BPBaselineConfig
class BPBaselineConfig extends Config(
  new ECE5504RocketConfig)
