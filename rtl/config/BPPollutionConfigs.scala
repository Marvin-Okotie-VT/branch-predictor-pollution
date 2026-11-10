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
import freechips.rocketchip.rocket._
import freechips.rocketchip.subsystem._  // Import subsystem configuration keys, including TilesLocated and InSubsystem

// leverage ECE5504RocketConfig , to compile run make -C "$HOME/rocket/chipyard/sims/verilator" CONFIG=BPBaselineConfig
class BPBaselineConfig extends Config(
  new ECE5504RocketConfig)

// Apply interrupt predictor settings to Rocket Tiles in the subsystem
class WithIntBP(settings: IntBPParams) extends Config((site, here, up) => {
  // Override the list of tiles located in the main subsystem
  case TilesLocated(InSubsystem) =>
    // read the tile list supplied by configurations.
    // map produces a new list by processing each tile attachment
    up(TilesLocated(InSubsystem), site).map {
      // Mstch a rocket tile attachment and name it 'tile'
      case tile: RocketTileAttachParams =>
        // Copy the attachment, replacing its tile parameters
        tile.copy(tileParams = tile.tileParams.copy(
          // Copy the core parameters, replacing only intBP.
          core = tile.tileParams.core.copy(intBP = settings)
        ))

      // Any non-Rocket tile attachments stays the same.
      case other => other
    }
})


// Infrastrucutre build check; training suppression is not implemented yet
class BPTrackingCheckConfig extends Config(
  // Set suppresTraining=true. The other IntBPParams parameters use the default values.
  new WithIntBP(IntBPParams(suppressTraining = true)) ++
  // Supply existing baseline configuration
  new BPBaselineConfig)