// PreserveHistRAS.scala
// Design 2 (history and RAS preservation)    
//   Logic: save the branch history and the return-address stack (RAS) when an
//   interrupt is taken, and put them back when the handler returns. 

package freechips.rocketchip.rocket

import chisel3._
import chisel3.util._

// History plus RAS pointer
class HistRASPtr(histLen: Int, nRAS: Int) extends Bundle {
  val history = UInt(histLen.W)
  val pos     = UInt(log2Up(nRAS).W)
  val count   = UInt(log2Up(nRAS + 1).W)
}

// Control signals for the HistRASPtr, one-cycle pulses at writeback.
class HistRASCtrl(histLen: Int, nRAS: Int, withCkpt: Boolean) extends Bundle {
  val save    = Bool()
  val restore = Bool()
  // The interrupted instruction's checkpoint, valid with save (preserveAtMepc only)
  val ckpt = if (withCkpt) Some(new HistRASPtr(histLen, nRAS)) else None
}

object PreserveHistRAS {
  def histLen(b: BTBParams): Int = b.bhtParams.map(_.historyLength).getOrElse(1)

  def ptr(b: BTBParams): HistRASPtr = new HistRASPtr(histLen(b), b.nRAS)

  def ctrl(b: BTBParams, intBP: IntBPParams): HistRASCtrl =
    new HistRASCtrl(histLen(b), b.nRAS, intBP.preserveCkpt)
}

