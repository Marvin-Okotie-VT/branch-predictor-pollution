// harness.c: starts and stops the periodic timer interrupt and handles it.
#include <stdint.h>
#include <stdlib.h>
#include <stdio.h>
#include "harness.h"

#define TIMER_INTERRUPT_CAUSE ((1UL << 63) | IRQ_M_TIMER)   // mcause: interrupt bit + code 7

#if HANDLER_HEAVY
void handler_work(void);   // handlers.c
#endif

// The interrupt period is read from memory, not built into the instructions, so every
// interval's binary has the same code at the same addresses and only this data differs.
#define NEVER_TICKS (1ULL << 40)
static volatile uint64_t interval_cfg[2] = {
    INTERVAL_TICKS ? INTERVAL_TICKS : NEVER_TICKS,   // [0] period used to set mtimecmp
    INTERVAL_TICKS,                                  // [1] value printed in the RESULT line
};

volatile uint64_t irq_count = 0;
stats_t stats;
stats_t h_stats;
static stats_t stats_begin;

static inline void stats_read(stats_t *s)
{
    s->cycles  = read_csr(mcycle);
    s->instret = read_csr(minstret);
    s->dirmiss = read_csr(mhpmcounter3);
    s->tgtmiss = read_csr(mhpmcounter4);
}

static inline void stats_add_delta(stats_t *sum, const stats_t *a, const stats_t *b)
{
    sum->cycles  += b->cycles  - a->cycles;
    sum->instret += b->instret - a->instret;
    sum->dirmiss += b->dirmiss - a->dirmiss;
    sum->tgtmiss += b->tgtmiss - a->tgtmiss;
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

// Overrides the weak handle_trap in common/syscalls.c. crt.S's trap_entry saves all
// registers, calls this with mcause and mepc, writes our return value to mepc, then mret.
uintptr_t handle_trap(uintptr_t cause, uintptr_t epc, uintptr_t regs[32])
{
    stats_t t0, t1;
    stats_read(&t0);                      // handler's own cost starts here
    (void)regs;

    if (cause != TIMER_INTERRUPT_CAUSE)
        exit(100 + (int)(cause & 0xff));  // unexpected trap: simulator reports FAILED, code 100 + cause

#if HANDLER_HEAVY
    handler_work();
#endif
    MTIMECMP0 += interval_cfg[0];         // next deadline; also clears the pending bit
    irq_count++;

    stats_read(&t1);
    stats_add_delta(&h_stats, &t0, &t1);
    return epc;                           // resume exactly where the main program stopped
}

void timer_start(void)
{
    MTIMECMP0 = MTIME + interval_cfg[0];  // first deadline, written before enabling
    set_csr(mie, MIP_MTIP);               // allow the machine timer interrupt
    set_csr(mstatus, MSTATUS_MIE);        // global machine-mode interrupt enable
}

void timer_stop(void)
{
    clear_csr(mstatus, MSTATUS_MIE);
    clear_csr(mie, MIP_MTIP);
}

void print_result(const char *bench, int ok)
{
    printf("RESULT bench=%s interval=%lu interval_cycles=%lu handler=%s irqs=%lu "
           "cycles=%lu instret=%lu dirmiss=%lu tgtmiss=%lu "
           "h_cycles=%lu h_instret=%lu h_dirmiss=%lu h_tgtmiss=%lu check=%s\n",
           bench, (unsigned long)interval_cfg[1],
           (unsigned long)interval_cfg[1] * CYCLES_PER_TICK, HANDLER_NAME,
           (unsigned long)irq_count,
           (unsigned long)stats.cycles, (unsigned long)stats.instret,
           (unsigned long)stats.dirmiss, (unsigned long)stats.tgtmiss,
           (unsigned long)h_stats.cycles, (unsigned long)h_stats.instret,
           (unsigned long)h_stats.dirmiss, (unsigned long)h_stats.tgtmiss,
           ok ? "pass" : "fail");
}



