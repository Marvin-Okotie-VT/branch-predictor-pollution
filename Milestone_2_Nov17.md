## Project description
Frequent interrupts pollute the branch predictor state of the program they interrupt, slowing it down after every interrupt. We implement and compare three ways to limit this on the RISC-V Rocket core: blocking the handler from training the predictor, saving and restoring branch history and the return address stack around the handler, and giving the handler its own small predictor.

## Project Timeline
- Milestone 1 (Nov 10): Shared foundation that all 3 designs make use of. A baseline config with performance counters, the design switches and handler-active signal, and a benchmark that runs under a periodic timer interrupt.
- Milestone 2 (Nov 17): Finish the measurement setup (baseline hardware check, misprediction printouts, heavy handler, full benchmark set, standard result line) and start the designs, with Design 1 working and a first sweep of the baseline.
- Milestone 3 (Dec 1): All three designs working and verified, with preliminary results for the baseline and each design for the presentation.
- Dec 1 to Dec 16: Full sweeps, Design 1 and 2 combined, Design 3 at smaller sizes, hardware cost, and the final report.

## Project Status
How far along the project are you? What is left to be completed?
Nov 15:  - Added training suppression config to branch pridictor
Nov 16: - Added FLAG and COMMIT trace records, enabled with +verbose +intbp_trace=1
        - Verified interrupted qsort completes successfully and reports 116 timer interrupts
        - Startup software interrupts also appear in the trace. (Misprediction tracing, parsing, and flag-timing validation remain pending)



## Challenges in development
Have you encountered any problems developing or testing your design?
Have you come across any new technical components that you found interesting?

## Changes to project plan
Have you had to adapt your project plan due to issues in development or the scope of the project?
- (Ahmed) took longer to implement trace.py than anticipated, will push back check_flag.py to Nov 17th or Nov 18th.

## Contributions
- Ahmed: Added optional handler transition and instruction commit tracing
- Marvin: Completed project scaffolding (design 1-3 files, trace and flag checks, per-design tests, and evaluation scripts), and infrastructure updates.
- Salvador: modified the frontend to have a configurable mode to not train the pridictor to support design 1

## AI Disclosure
What parts of the project have you used AI for?
- Used Claude (Anthropic) to guide implementation in an integrated development enviornment.  
How have you validated that the AI outputs are correct?
- Each file was built and tested on ECE5504RocketConfig before committing and the qsort build was compared against our previous hw/lab binaries, the calibration was checked at two lengths, the interrupt test had to match the expected count exactly, and qsort had to pass its own self-check at every interrupt interval.
- Minimal assistance with explaining and debugging trace.py. All code manually produced and typed.