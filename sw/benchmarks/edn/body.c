/* Embench edn, run 5 times per measurement (about 250K instructions). */
#define EMBENCH_SRC  "src/edn/libedn.c"
#define EMBENCH_REPS 5
#include "embench/embench_body.c"
