# Spec of Record: Skills

**Reference Key:** File \
**Required:** Description

| File | Description |
|---|---|
| `registered-skills.md` | The registered skills, the rules each serves, and how to invoke a skill and run its scripts |
| `authoring-a-skill.md` | How to name and organize a skill: its `SKILL.md` and triggering description, a `## Workflow` whose steps cite the rules governing them, the checks named for rules the skill keeps, its `scripts/` and `references/` directories, the code skills share, and where its scratch space, plans and serving folder go. How to write its Python scripts: flags named verb-target, imports kept to the standard library where achievable, a copy of the canon's values or the canon read in place, forms read from the canon beside the script and the project's data from its root, the canon-spec annotations citing the checks a unit carries out, and a skill's account of its script kept true. How to write a script's tests: a folder per script, the markers and annotations saying what a test holds, what the runner hands a test, the shape of a test, fixtures and their index, and a test that works from fixtures alone. How a run is made by the design script or by hand, what it leaves to the person using the machine, how runs take turns at the run folder, and its report. When a changed script's tests run, which paths the run takes or refuses, and the checks made with each run and of the tests' folder as a whole. How to design and grade agent evaluations, compare versions, and turn failures in actual use into regression cases. How to select affected cases during a build and account for every required case and reading at final audit, including failures, gaps, and checks without cases. |
