#include <stdint.h>
#include <stdio.h>

#define CSR_MHPMEVENT3 0x323
#define CSR_MHPMCOUNTER3 0xb03
#define BRANCH_MISPREDICTION_EVENT 0x2001

static volatile uint32_t taken_count;
static volatile uint32_t not_taken_count;

static inline void configure_branch_misprediction_counter(void)
{
  asm volatile ("csrw %0, %1"
                :: "i"(CSR_MHPMEVENT3), "r"((uint64_t)BRANCH_MISPREDICTION_EVENT));
}

static inline void clear_counter(void)
{
  asm volatile ("csrw %0, zero" :: "i"(CSR_MHPMCOUNTER3));
}

static inline uint64_t read_counter(void)
{
  uint64_t value;
  asm volatile ("csrr %0, %1" : "=r"(value) : "i"(CSR_MHPMCOUNTER3));
  return value;
}

int main(void)
{
  uint32_t state = 0x12345678;

  taken_count = 0;
  not_taken_count = 0;
  configure_branch_misprediction_counter();
  clear_counter();

  for (uint32_t i = 0; i < 2048; ++i) {
    state ^= state << 13;
    state ^= state >> 17;
    state ^= state << 5;

    if (state & 1) {
      ++taken_count;
    } else {
      ++not_taken_count;
    }
  }

  uint64_t branch_mispredictions = read_counter();
  printf("branch mispredictions=%lu taken=%u not_taken=%u\n",
         (unsigned long)branch_mispredictions,
         taken_count,
         not_taken_count);

  return branch_mispredictions == 0;
}
