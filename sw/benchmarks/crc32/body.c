/* Embench crc32, run 17 times per measurement (about 250K instructions). */
#define EMBENCH_SRC  "src/crc32/crc_32.c"
#define EMBENCH_REPS 17
#include "embench/embench_body.c"
