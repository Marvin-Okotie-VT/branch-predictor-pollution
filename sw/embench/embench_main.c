/* Harness side of an Embench program. It is a separate translation unit from
   embench_body.c so util.h and harness.h names can't clash with Embench's
   globals (statemate alone defines init, time, step and interface).

   Each sw/benchmarks/<prog>/main.c defines EMBENCH_NAME, then includes this file. */
#include "util.h"
#include "harness.h"

int embench_reps (void);
int embench_body (int reps);
void initialise_benchmark (void);
int verify_benchmark (int result);

int main (int argc, char **argv)
{
  int reps = embench_reps ();

  initialise_benchmark ();
  embench_body (1);  //one warm-up pass, similar to Embench's warm_caches(1)

  setStats (1);
  timer_start ();    //run with the timer interrupt
  stats_start ();    //count cycles, instructions, and mispredictions
  int result = embench_body (reps);
  stats_stop ();
  timer_stop ();
  setStats (0);

  /* Every pass recomputes from the same inputs, so the result and the state
     Embench checks don't depend on the repetition count. */
  int ok = verify_benchmark (result) == 1;
  print_result (EMBENCH_NAME, ok);
  return !ok;
}
