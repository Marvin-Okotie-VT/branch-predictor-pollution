# Dependencies

- Chipyard: course checkout `chipyard`, commit `11026bca`
- rocket-chip: commit `749a3eae9678bc70b029c5b9091fae33fad539c4` (our rtl/rocket files are modified copies from this commit - https://github.com/chipsalliance/rocket-chip) 
- Verilator: Verilator 5.020 2024-01-01 rev conda-forge build 0
- RISC-V GCC: riscv64-unknown-elf-gcc (g2ee5e430018) 12.2.0
- Benchmarks: course homework programs (qsort and dhrystone), Embench IoT crc32, edn, statemate, slre from Chipyard's software/embench/embench-iot
- riscv-tests: commit a6ab6ae6008ffc2ea907ea9f6d2b8379583e7d56 (sw/common from benchmarks/common and env/encoding.h; sw/benchmarks from benchmarks/)


- Benchmarks: qsort and dhrystone from riscv-tests (above); , commit d9b30cd (GPL-3.0, sw/embench/COPYING)
