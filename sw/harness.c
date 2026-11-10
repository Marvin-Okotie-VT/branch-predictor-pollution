// harness.c: starts and stops the periodic timer interrupt and handles it.
#include <stdint.h>
#include <stdlib.h>
#include "harness.h"

#define TIMER_INTERRUPT_CAUSE ((1UL << 63) | IRQ_M_TIMER)   // mcause: interrupt bit + code 7

volatile uint64_t irq_count = 0;

void timer_start(void)
{
#if INTERVAL_TICKS > 0
    MTIMECMP0 = MTIME + INTERVAL_TICKS;   // first deadline, written before enabling
    set_csr(mie, MIP_MTIP);               // allow the machine timer interrupt
    set_csr(mstatus, MSTATUS_MIE);        // global machine-mode interrupt enable
#endif
}

void timer_stop(void)
{
    clear_csr(mstatus, MSTATUS_MIE);
    clear_csr(mie, MIP_MTIP);
}

// Overrides the weak handle_trap in common/syscalls.c. crt.S's trap_entry saves all
// registers, calls this with mcause and mepc, writes our return value to mepc, then mret.
uintptr_t handle_trap(uintptr_t cause, uintptr_t epc, uintptr_t regs[32])
{
    (void)regs;
    if (cause != TIMER_INTERRUPT_CAUSE)
        exit(100 + (int)(cause & 0xff));  // unexpected trap: simulator reports FAILED, code 100 + cause

    MTIMECMP0 += INTERVAL_TICKS;          // next deadline; also clears the pending bit
    irq_count++;
    return epc;                           // resume exactly where the main program stopped
}