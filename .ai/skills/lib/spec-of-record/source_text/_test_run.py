"""Test run for spec text."""


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run
# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § Where a Test Run Writes
# where a run of the tests writes, among the working files, the report it leaves there, and the name a run
# started by another is told its own folder under
TEST_RUN, TEST_REPORT, TEST_RUN_NAMED = ".ai/tmp/tests", "report.xml", "SPEC_OF_RECORD_TEST_RUN"

# the process that started a run, and when it started, handed to the run it starts
TEST_RUN_STARTER = "SPEC_OF_RECORD_TEST_RUN_STARTER"
