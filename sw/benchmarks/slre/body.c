/* Embench slre, run 9 times per measurement (about 250K instructions). */
#define EMBENCH_SRC  "src/slre/libslre.c"
#define EMBENCH_REPS 9
#include "embench/embench_body.c"
