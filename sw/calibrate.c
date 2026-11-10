// calibrate.c: measures core cycles(@500MHz) per tick of the machine timer (mtime at 1 MHz).
// Interrupt periods are set in mtime ticks; this ratio converts them to core cycles.
#include <stdint.h>
#include <stdio.h>
#include "encoding.h"

#define MTIME (*(volatile uint64_t *)((uintptr_t)CLINT_BASE + 0xBFF8))

static void measure(uint64_t ticks)
{
    uint64_t t0 = MTIME;
    while (MTIME == t0) ;                    // wait for a tick edge 
    t0 = MTIME;
    uint64_t c0 = read_csr(mcycle);

    while (MTIME - t0 < ticks) ;             // spin for `ticks` ticks

    uint64_t c1 = read_csr(mcycle);
    uint64_t t1 = MTIME;
    printf("ticks=%lu cycles=%lu cycles_per_tick=%lu\n",
           (unsigned long)(t1 - t0), (unsigned long)(c1 - c0),
           (unsigned long)((c1 - c0) / (t1 - t0)));
}

int main(void)
{
    measure(100);
    measure(1000);
    return 0;
}