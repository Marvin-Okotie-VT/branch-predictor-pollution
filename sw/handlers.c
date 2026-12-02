// handlers.c: the heavy interrupt handler
// software harness    Owner: ________
// Project background: README.md, "Project context". Read that first.
//
// WHAT THIS IS
//   The work the handler does on each interrupt. It stands in for a realistic embedded
//   interrupt service routine.
//
// WHY IT MATTERS
//   The handler has to disturb the predictor the way real handler code would in order to accurately measure pollution. i.e
//   Conditional branches that depend on data (trains the direction predictor), and real function
//   calls and returns (uses the return-address stack). It also has to do identical work on every
//   run and on every design.
//
// MUST PROVIDE
//   - A function the handler calls each interrupt, with the properties above.
//   - Deterministic: same work every run, though the data can differ between interrupts.
//   - Not optimized away by the compiler.
//
// DONE WHEN
//   - Its average cycles per interrupt is measured, and its size is chosen so it takes well under
//     the shortest interrupt period we plan to test (report the number to the team).

#include <stddef.h>
#include <stdint.h>

#define RX_LEN 4
#define CRC32_POLY 0xEDB88320u

static uint32_t lcg_state = 0xC0FFEE01u;
static volatile uint8_t rx_buf[RX_LEN];
static volatile uint32_t pkt_crc;
static volatile uint32_t handler_work_count;

static __attribute__((noinline)) uint32_t crc32(
    const volatile uint8_t *data, size_t length)
{
    uint32_t crc = 0xFFFFFFFFu;

    for (size_t i = 0; i < length; ++i) {
        crc ^= data[i];
        for (unsigned bit = 0; bit < 8; ++bit) {
            if (crc & 1u)
                crc = (crc >> 1) ^ CRC32_POLY;
            else
                crc >>= 1;
        }
    }

    return ~crc;
}

static __attribute__((noinline)) void process_packet(void)
{
    for (size_t i = 0; i < RX_LEN; ++i) {
        lcg_state = lcg_state * 1103515245u + 12345u;
        rx_buf[i] = (uint8_t)(lcg_state >> 24);
    }

    pkt_crc ^= crc32(rx_buf, RX_LEN);
}

__attribute__((noinline)) void handler_work(void)
{
    process_packet();
    ++handler_work_count;
}
