# Code

A test for code goes through the public interface the ticket's `Tested at:` line names, one behaviour at a time, in the build skill's order: one failing test, the code that makes it pass, then the next.

## A good test

- **One behaviour, named for it.** "export of 3 invoices returns a 3-row CSV", not "test_export". An "and" in the name means two tests.
- **Through the interface.** Call the public function or run the script with its real arguments; assert what it returns, prints, exits with or writes. Do not test private helpers, and do not check a side table the code writes when the interface can show the result ("createUser makes the user retrievable", not "createUser inserts a row").
- **Literal expected values.** `self.assertEqual(slugify("Hi, there!"), "hi-there")`. A table of literal inputs and literal wants is the best shape for several cases. Never `expected = items.reduce(...)` or a call to the code's own helper: that passes by construction.
- **Survives a rewrite.** If the inside can be rewritten with the same behaviour and the test breaks, it tests the inside.

## Fixtures

- A file the code reads (a licence, a transcript, a config, a state.md) is copied from a real one into the test's fixture folder, cut down only as far as it still holds what the code reads. Name the source in a comment beside it.
- A real file that shows a bug is the regression test for it: keep it.
- Mocks only at the edge the project does not own (a paid API, the network, the clock, randomness). Never mock your own module. A mock that copies only the fields the test reads hides the field the code will read next: copy the whole real shape.
- An assertion on the mock itself ("the mock was called") tests the mock. Assert the result the caller sees.

## The red run

- Write the one test, run it, read the failure. It must fail on the assertion, with the message step 2 named ("'stop' != 'pass'"), not on an import error or a typo.
- On work already written (a test added later, or the check skill's step 1), stash only the source change, new files included, and keep the test out of the stash: `git stash push -u -- <source paths>`. Run the test, see it fail, restore with `git stash pop`. A test that passes with the change stashed proves nothing.

## The mutation check

Before calling the tests done, change the code by hand in each of these ways, one at a time, run the tests, and undo the change. The work is not committed yet, so save it first (`cp <file> <file>.keep`, or work on a scratch copy the tests import) and undo from that copy, never with `git checkout`, which throws the uncommitted work away. At least one test must fail each time:

- a wrong constant or argument;
- the other branch of an `if`;
- a missing step or side effect;
- an empty or default return;
- no check for empty, missing or broken input.

A change no test catches is a behaviour nobody protects, or a test that asserts nothing. Add the test, or say in the report that it is not covered. A change that cannot alter any output (an equivalent mutant) is named and left, not chased.

## The whole suite

Run the project's own test command (`python3 -m unittest discover -s tests`, `npm test`, whatever the repo uses) after the last test passes. A failure in it, yours or not, goes in the report by name.

Done when each behaviour has a test with a literal expected value and a real fixture where the code reads a file, each test was red for the right reason, every mutation above was caught or reported, and the whole suite passed.
