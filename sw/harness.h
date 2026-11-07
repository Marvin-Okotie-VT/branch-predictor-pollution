// harness.h / harness.c
// software harness    Owner: ________
// Project background: README.md, "Project context". Read that first.
//
// WHAT THIS IS
//   The bare-metal code used by all benchmarks. It makes a periodic timer interrupt fire while the
//   benchmark runs, handles each interrupt, and measures what happened.
//
// WHY IT MATTERS
//   The handler running in the middle of the benchmark is what pollutes the branch predictor. 
//   Every design runs these same binaries, so any difference in results has to come from the hardware.
//
// MUST PROVIDE
//   - A periodic machine-timer interrupt at a period set at compile time, in core cycles.
//     Period 0 means no interrupts (the reference run).
//   - A handler that does a fixed amount of work, then schedules the next interrupt.
//     Two variants chosen at compile time: trivial (just reschedule) and heavy (see handlers.c).
//   - Measurements for the measured region of the benchmark, split into the main program and the
//     handler: cycles, branch mispredictions, target mispredictions, and the number of interrupts.
//   - One line of output per run, in this form, so a script can parse it later:
//       RESULT bench=<name> interval=<cycles> handler=<trivial|heavy|none> cycles=<n> bmiss=<n>
//              tmiss=<n> irqs=<n> h_cycles=<n> h_bmiss=<n> h_tmiss=<n> check=<pass|fail>
//     (one line; add fields if useful, but don't rename these)
//
// DONE WHEN
//   - qsort with the trivial handler prints a RESULT line with a plausible interrupt count
//     (about cycles / interval).
//   - The counters behave: a loop whose branch always goes the same way shows almost no
//     mispredictions, and a loop branching on random data shows many.
