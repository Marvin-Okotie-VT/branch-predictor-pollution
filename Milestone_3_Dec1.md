## Project description
Briefly describe the project goals.

## Project Timeline
State your timeline for the project development. What do you aim to achieve at each of the project milestones?

## Project Status
How far along the project are you? What is left to be completed?
Nov 18: - Implemented check_flag.py and validated 116 timer interrupt entry/return pairs on qsort.

Nov 23: - Added branch direction and target misprediction counters to the software harness
        - Added counter_test, which checks both counters on loops with known behavior (all pass)

Nov 24: - The harness now measures the interrupt handler separately, so main-program results exclude the handler's own cycles and mispredictions
        - Each run prints one RESULT line with the interval, handler type, interrupt count, totals, handler totals, and whether qsort sorted correctly
        - One command (make matrix) builds qsort at every interrupt interval
        - Verified on BPBaselineConfig: qsort passes at every interval tested, and each interrupt costs exactly 113 instructions, 16 of them in the handler

Nov 30: Heavy handler Implementation for a deterministic packet refiller and bitwise CRC workload with RX_LEN=4. qsort passes on BPBaselineConfig at 4, 10, 20, 100, and 200 timer ticks. Average handler cycles per interrupt (h_cycles / irqs) were 471, 510, 522, 556, and 703 
        - At 4 ticks, qsort also passes on BPSuppressConfig (Design 1: 494 average handler cycles/IRQ) and BPSplitConfig (Design 3: 469 cycles/IRQ). The baseline records about 26 handler direction mispredictions/IRQ at this interval. Design 2 does not yet have a configuration to test.
        - These are initial qsort measurements, not the full benchmark/configuration sweep.

Dec 2: - Implemented Design 2: the branch history and RAS are saved when an interrupt is taken and restored when the handler returns (MRET)
        - Two versions: BPPreserveLiveConfig restores the state copied at the trap, and BPPreserveConfig restores the state as of the interrupted instruction (mepc), using a copy carried with each fetch packet. BPSuppressPreserveConfig combines Designs 1 and 2
        - Added check_d2.py, which reads the simulation log and checks that the history and RAS right after each MRET equal what was saved. It passes on qsort at 4 and 20 ticks for both versions
        - Preliminary qsort result (heavy handler, about 10K cycles between interrupts): our first runs at 20 ticks suggested the mepc copy removed almost all extra main-program direction mispredictions, but that depended on where the interrupts happened to land. Averaged over 19 to 21 ticks in the Dec 2 sweep, the mepc copy gives 3.31 extra direction mispredictions per interrupt against 3.44 for the baseline, so qsort shows no clear Design 2 effect. Dhrystone, which is call-heavy with predictable branches, does show it: at about 10K cycles the mepc copy cuts extra direction mispredictions per interrupt from 5.41 to 1.32 and target mispredictions from 10.58 to 7.30, while the live copy (5.26 and 11.92) does no better than the baseline.
        - Added Dhrystone (from riscv-tests) as a second benchmark, with a check of its final values in the RESULT line

## Challenges in development
Have you encountered any problems developing or testing your design?
Have you come across any new technical components that you found interesting?

With the trivial handler, interrupts barely change the main program's branch mispredictions (11,779 without interrupts vs. 11,808 with 119 interrupts), even though our most frequent setting already interrupts more often than typical real workloads such as RTOS ticks and motor control loops. This showed us that pollution depends mainly on how much predictor state the handler itself trains, not on how often interrupts arrive. The trivial handler has a single branch that always goes the same way, so it leaves the predictor almost untouched and serves as a low-pollution reference.The heavy handler, next, will be modeled on a realistic interrupt routine (packet receive with a CRC check) to provide the pollution case the designs are meant to reduce.

Rocket never repairs the RAS, and it only repairs the branch history on a misprediction. When an interrupt is taken, the instructions already fetched after the interrupted one have pushed, popped, and shifted the history before they are flushed, and those updates are applied again when they are fetched after MRET. Simply saving the state at the trap saves that error too, so Design 2 also has a version that restores the state as of mepc. On qsort the differences between configs are small, close to the variation caused by where interrupts happen to land, because most of its mispredictions come from data-dependent comparisons and it barely uses the RAS. Dhrystone is call-heavy with predictable branches, so it should show more of the effect.

## Changes to project plan
N/A

## Contributions
- Ahmed: Implemented check_flag.py and validated the handler-active signal on 116 timer interrupts.
- Marvin: Added misprediction counters, measured the handler separately from the main program, added a one-line statistics(cycles, mispredictions, interrupt count.. etc) summary(RESULT) printed after each run; implemented Design 2 and check_d2.py, and added the Dhrystone benchmark
- Salvador: Added check_d1.py, which verifies Design 1 from a simulation log


## AI Disclosure
Refer to the syllabus for the class AI policy.
Utilized AI for debugging check_flag.py. Code manually produced and typed. 
Used Claude to update the Makefile to build every interrupt interval with one command and to draft the misprediction counter's tests; reviewed, integrated, and verified on the simulator by running counter_test and checking qsort passes at every interval.