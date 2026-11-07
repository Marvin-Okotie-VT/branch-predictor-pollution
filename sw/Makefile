# sw/Makefile
# software harness    Owner: ________
#
# WHAT THIS IS
#   Builds every benchmark under every interrupt setting we test, from one source tree.
#
# WHY IT MATTERS
#   Every hardware config runs the exact same binaries, and anyone can rebuild them identically.
#   Binaries are never committed (build/ is gitignored).
#
# MUST PROVIDE
#   - Binaries named  build/<bench>_i<interval>_<handler>.riscv  (later sweep scripts rely on this),
#     e.g. qsort_i5000_heavy.riscv; interval 0 with handler none is the no-interrupt reference.
#   - The list of intervals and handlers in one easy-to-edit place.
#   - Start with intervals from about 100000 cycles down to a few thousand, and both handlers.
#
# DONE WHEN
#   - `make` in sw/ builds the full set, and the binaries run on BPBaselineConfig.
#
# POINTERS
#   - Reuse the compiler flags, startup code and linker script the homework programs were built with.
