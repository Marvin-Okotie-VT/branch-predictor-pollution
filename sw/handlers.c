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
