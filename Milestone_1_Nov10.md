## Project description
Frequent interrupts pollute the branch predictor state of the program they interrupt, slowing it down after every interrupt. We implement and compare three ways to limit this on the RISC-V Rocket core: blocking the handler from training the predictor, saving and restoring branch history and the return address stack around the handler, and giving the handler its own small predictor.

## Project Timeline
- Milestone 1 (Nov 10): Shared foundation that all 3 designs make use of. A baseline config with performance counters, the design switches and handler-active signal, and a benchmark that runs under a periodic timer interrupt.
- Milestone 2 (Nov 17): Finish the measurement setup (baseline hardware check, misprediction printouts, heavy handler, full benchmark set, standard result line) and start the designs, with Design 1 working and a first sweep of the baseline.
- Milestone 3 (Dec 1): All three designs working and verified, with preliminary results for the baseline and each design for the presentation.
- Dec 1 to Dec 16: Full sweeps, Design 1 and 2 combined, Design 3 at smaller sizes, hardware cost, and the final report.

## Project Status
Nov 6:  - Initialized repo and set up wireframe for the project 

Nov 7:  - Created BPBaseline Config and verified building with Verilator 
        - Created small test for counting branch mispredictions 
        - Added check-baseline-verilog to keep track of changes to baseline hardware

Nov 8:  - Added interrupt predictor configuration parameters and handler-active signal scaffolding
        - All settings disabled by default. Succesffuly rebuilt. Enabled configuration and baseline verilog
          comparison needs to be checked. 
          
Nov 9:  - Confirmed that baseline hardware remains unchanged when all switches are off
        - Created WithIntBP which applies settings to Rocket core while maintaing other parameters
        - Created BPTrackingCheckConfig which enables yesterdays handler-active signal scaffolding
        - Copied the riscv-tests startup code and qsort into sw/
        - Measured 500 core cycles per timer tick on ECE5504RocketConfig (500 MHz core, 1 MHz timer)
        - Timer interrupt harness with a trivial handler. A spin-loop test gives the expected interrupt count at every interval tested
        - qsort runs under periodic interrupts and passes its self-check at intervals from 2,000 to 50,000 cycles (3 to 115 interrupts per run)

## Challenges in development
The timer only ticks once every 500 core cycles, so interrupt periods can only be set in steps of 500 cycles. This is fine for the range we plan to sweep, but the harness specifies periods in timer ticks rather than cycles.

Our first qsort runs showed the cycle cost per interrupt falling as interrupts became more frequent (about 550, 400, and 300 cycles). When interrupts are rare, the handler's code, stack, and predictor entries go cold between interrupts, and when they are frequent they stay warm. Total cycles therefore mix the handler's own cost with the pollution we want to measure, so the harness for Milestone 2 will report handler cycles and mispredictions separately from the main program's.

## Changes to project plan
Have you had to adapt your project plan due to issues in development or the scope of the project?
- Not at this point.

## Contributions
- Ahmed:  Added the interrupt predictor parameters and handler-active signal scaffolding (all disabled by default), and the enabled configurations for interrupt predictor tracking (WithIntBP and BPTrackingCheckConfig)
- Marvin: Set up the repo structure and split the shared foundation into workstreams. Created the initial software harness consisting of riscv-tests framework and Makefile, timer calibration, the timer interrupt harness and its test, and qsort running under periodic interrupts.
- Salvador: Created BPBaseline configuration and mispredtion test counter 

## AI Disclosure
What parts of the project have you used AI for?
- Used Claude (Anthropic) to plan the repo structure and milestone split, to draft the scaffolding script and link.sh, and to explain Chipyard functionality.  
How have you validated that the AI outputs are correct?
- Each file was built and tested on ECE5504RocketConfig before committing and the qsort build was compared against our previous hw/lab binaries, the calibration was checked at two lengths, the interrupt test had to match the expected count exactly, and qsort had to pass its own self-check at every interrupt interval.
