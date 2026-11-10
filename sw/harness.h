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

extern volatile uint64_t irq_count;

void timer_start(void);
void timer_stop(void);

#endif