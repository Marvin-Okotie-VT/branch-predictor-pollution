// counter_test.c: checks the misprediction counters on three loops with defined behaviour.
// Fails = misprediction count outside the expected range(0 to 1010).
#include <stdio.h>
#include "harness.h"

#define N 1000

volatile uint32_t sink;                  // volatile to prevent the compiler from optimizing away the loops

static uint32_t rnum = 0x12345678;
static inline uint32_t xorshift(void)    // pseudo-random bits
{
    rnum ^= rnum << 13; rnum ^= rnum >> 17; rnum ^= rnum << 5;
    return rnum;
}

__attribute__((noinline)) static void fa(void) {    // a function to call indirectly
     sink += 1; 
    }
__attribute__((noinline)) static void fb(void) {
     sink += 2; 
    }
static void (*volatile targets[2])(void) = { fa, fb };

static int expect(const char *loop, const char *what, uint64_t v, uint64_t lo, uint64_t hi)
{
    int ok = v >= lo && v <= hi;
    printf("loop=%s %s=%lu expected=%lu..%lu %s\n", loop, what,
           (unsigned long)v, (unsigned long)lo, (unsigned long)hi, ok ? "ok" : "FAIL");
    return !ok;
}

int main(void)
{
    int fail = 0;

    // a. Predictable: the branch always goes the same way.
    stats_start();
    for (int i = 0; i < N; i++)
        if (sink != 0xdeadbeef) sink++;
    stats_stop();
    fail |= expect("predictable", "dirmiss", stats.dirmiss, 0, 10);
    fail |= expect("predictable", "tgtmiss", stats.tgtmiss, 0, 10);

    // b. Random direction: the branch depends on a pseudo-random bit.
    stats_start();
    for (int i = 0; i < N; i++)
        if (xorshift() & 1) sink++;
    stats_stop();
    fail |= expect("random", "dirmiss", stats.dirmiss, N / 4, 3 * N / 4);

    // c. Alternating target: an indirect call that switches function every iteration.
    stats_start();
    for (int i = 0; i < N; i++)
        targets[i & 1]();
    stats_stop();
    fail |= expect("alternating", "tgtmiss", stats.tgtmiss, 8 * N / 10, N + 50);
    fail |= expect("alternating", "dirmiss", stats.dirmiss, 0, 10);

    return fail;   // nonzero = FAILED in the simulator
}