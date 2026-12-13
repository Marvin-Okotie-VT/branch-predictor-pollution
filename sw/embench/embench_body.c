/* Embench side of an Embench program: the benchmark source, Embench's support
   code and the extra library routines, all in one translation unit. That lets
   embench_body() call the benchmark's static benchmark_body() with our own
   repetition count instead of Embench's LOCAL_SCALE_FACTOR, which would run
   each program for millions of cycles. The Embench files are unmodified.

   Each sw/benchmarks/<prog>/body.c defines EMBENCH_SRC (path relative to this
   folder) and EMBENCH_REPS, then includes this file. */

#define CPU_MHZ 1   /* only used by Embench's 'benchmark()', which we never call */
#ifndef NDEBUG
#define NDEBUG      /* beebsc.c's assert() would otherwise need newlib's __assert_func, which isn't linked */
#endif

/* slre calls tolower(), isxdigit(), isdigit() and isspace(). newlib defines them as macros that read
   its ctype table, which aren't linked. Undefining them routes the calls to
   the functions in embench_libc.c. ctype.h's include guard keeps them
   undefined when the benchmark includes it again. */
#include <ctype.h>
#undef tolower
#undef isxdigit
#undef isdigit
#undef isspace

#include "support/beebsc.c"
#include "embench_libc.c"
#include EMBENCH_SRC

int embench_reps (void)
{
  return EMBENCH_REPS;
}

int embench_body (int reps)
{
  return benchmark_body (reps);
}
