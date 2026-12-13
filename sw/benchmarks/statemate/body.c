/* Embench statemate, run 400 times per measurement (about 250K instructions). */
#define EMBENCH_SRC  "src/statemate/libstatemate.c"
#define EMBENCH_REPS 400
#include "embench/embench_body.c"
