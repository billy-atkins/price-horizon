## Feedback Received

This check reads the canon for each place where feedback reaches the builder, against [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). The reader makes the semantic checks that stand under that section. Which of them an audit's reader makes is as [`specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks § Feedback received`](/specs/methodology/semantic-check-methods/specification-reading-checks.md#feedback-received) has it.

What is easy to miss:
- a place where feedback reaches the builder that never names it as feedback: a step that runs a script and says what to do when it refuses, a step where a test may fail, a step taking a report up, or a step telling apart what the user says. Each such place cites the section, though nothing in its words is about how feedback is taken in;
- a place that cites the section and then says again, in other words, part of what the section says, such as that the feedback is given to help or that it may be a symptom.
