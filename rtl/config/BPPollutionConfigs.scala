// BPPollutionConfigs.scala
//   Chipyard configs for our project. link.sh places this file next
//   to Chipyard's own configs, so it can build on the course's ECE5504RocketConfig.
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


class BPSuppressConfig extends Config(
  new WithIntBP(IntBPParams(suppressTraining = true)) ++
  new BPBaselineConfig)

class BPTrackingCheckConfig extends BPSuppressConfig

class BPSplitConfig extends Config(
  new WithIntBP(IntBPParams(handlerBTB = Some(BTBParams()))) ++
  new BPBaselineConfig)

// Design 2 history and RAS restored at MRET to their state at the interrupted instruction (mepc)
class BPPreserveConfig extends Config(
  new WithIntBP(IntBPParams(preserveHistRAS = true)) ++
  new BPBaselineConfig)

// Design 2 live copy at the trap, including updates from instructions the interrupt flushed
class BPPreserveLiveConfig extends Config(
  new WithIntBP(IntBPParams(preserveHistRAS = true, preserveAtMepc = false)) ++
  new BPBaselineConfig)

// Designs 1 + 2, handler can't train the BTB/BHT, and history/RAS are restored at MRET
class BPSuppressPreserveConfig extends Config(
  new WithIntBP(IntBPParams(suppressTraining = true, preserveHistRAS = true)) ++
  new BPBaselineConfig)

// Designs 2 + 3: the handler uses its own predictor, and the main predictor's history/RAS
// are restored at MRET to their state at the interrupted instruction (mepc)
class BPSplitPreserveConfig extends Config(
  new WithIntBP(IntBPParams(preserveHistRAS = true, handlerBTB = Some(BTBParams()))) ++
  new BPBaselineConfig)

// Designs 1 + 2 + 3: as above; the handler can't train any BTB/BHT, including its own
class BPSuppressSplitPreserveConfig extends Config(
  new WithIntBP(IntBPParams(suppressTraining = true, preserveHistRAS = true, handlerBTB = Some(BTBParams()))) ++
  new BPBaselineConfig)