## Agent Agnostic

The instructions in Spec of Record's scope, both `AGENTS.md` files and each registered skill, stay agnostic of which agent reads them. They use no vendor-specific instruction filename and no tool-specific directory, and they assume nothing about which model, CLI, or editor is running.

**The test.** Would anything new still make sense to an agent from a different vendor, or to a person reading it directly?

**The one exception.** Anything written for one tool is allowed, and only because it carries no content:
- an opt-in helper outside the methodology's scope, named for the tool it serves, may wire that tool up to the agnostic content;
- an agent may use project-local discovery settings to load the shared skills.

Local discovery settings stay outside version control and outside the scope. A skill stays readable directly when the agent has no discovery settings.

**Naming a helper.** The root `AGENTS.md` may name the project's opt-in helpers and the tools they serve, so that someone using such a tool finds its helper. Naming them is no instruction written for one tool. Every instruction reads the same to an agent that runs no helper.
