// calibrate.c
// software harness    Owner: ________
//
// WHAT THIS IS
//   A standalone program that measures how many core cycles pass per tick of the machine timer.
//
// WHY IT MATTERS
//   The timer doesn't necessarily tick once per core cycle in Chipyard, but our interrupt periods
//   are specified in core cycles. Without this ratio, the periods we report would be wrong.
//
// DONE WHEN
//   - The ratio is measured and used by the Makefile.
//   - The team is told the number. If it's large (hundreds of cycles per tick), short interrupt
//     periods become too coarse and we need to discuss a fix early.
