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
        exit(100 + (int)(cause & 0xff));  // unexpected trap

    MTIMECMP0 += INTERVAL_TICKS;          // next deadline; also clears the pending bit
    irq_count++;
    return epc;                           // resume exactly where the main program stopped


}


stats_t stats;
static stats_t stats_begin;

static inline void stats_read(stats_t *s)
{
    s->cycles  = read_csr(mcycle);
    s->instret = read_csr(minstret);
    s->dirmiss = read_csr(mhpmcounter3);
    s->tgtmiss = read_csr(mhpmcounter4);
}

void stats_start(void)
{
    write_csr(mhpmevent3, HPM_DIRECTION_MISPREDICT); 
    write_csr(mhpmevent4, HPM_TARGET_MISPREDICT);
    stats_read(&stats_begin);
}

void stats_stop(void)
{
    stats_t end;
    stats_read (&end);
    stats.cycles  = end.cycles  - stats_begin.cycles;
    stats.instret = end.instret - stats_begin.instret;
    stats.dirmiss   = end.dirmiss   - stats_begin.dirmiss;
    stats.tgtmiss   = end.tgtmiss   - stats_begin.tgtmiss;
}



