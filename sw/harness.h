// harness.h: timer-interrupt harness shared by every benchmark.
#ifndef HARNESS_H
#define HARNESS_H

#include <stdint.h>
#include "encoding.h"

// CLINT machine timer, hart 0 (CLINT_BASE comes from encoding.h and matches the generated .dts)
#define MTIMECMP0 (*(volatile uint64_t *)((uintptr_t)CLINT_BASE + 0x4000))
#define MTIME     (*(volatile uint64_t *)((uintptr_t)CLINT_BASE + 0xBFF8))

#define CYCLES_PER_TICK 500        // measured by calibrate.c on ECE5504RocketConfig

// Interrupt period in mtime ticks; 0 = no interrupts. Set at build time with -DINTERVAL_TICKS=<n>.
#ifndef INTERVAL_TICKS
#define INTERVAL_TICKS 0
#endif

// Handler variant, DHANDLER_HEAVY=1 adds handler_work() (handlers.c).
#ifndef HANDLER_HEAVY
#define HANDLER_HEAVY 0
#endif

#if INTERVAL_TICKS == 0
#define HANDLER_NAME "none"
#elif HANDLER_HEAVY
#define HANDLER_NAME "heavy"
#else
#define HANDLER_NAME "trivial"
#endif

// Rocket hardware performance counters
// bits 7:0 = event set, bits above = mask of events in that set (pinned RocketCore.scala, EventSets).
#define HPM_DIRECTION_MISPREDICT    0x2001   // set 1, bit 5: conditional branch went the wrong direction
#define HPM_TARGET_MISPREDICT       0x4001   // set 1, bit 6: right direction (or a jump), wrong target

typedef struct {
    uint64_t cycles;
    uint64_t instret;
    uint64_t dirmiss;
    uint64_t tgtmiss;
} stats_t;

extern volatile uint64_t irq_count;   // interrupts taken in the current stats region
extern stats_t stats;                 // totals for the most recent stats_start/stats_stop region
extern stats_t h_stats;               // the part of those totals spent inside handle_trap
 
void timer_start(void);
void timer_stop(void);

void stats_start(void);
void stats_stop(void);

void print_result(const char *bench, int ok);

#endif