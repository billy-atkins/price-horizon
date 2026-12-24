## Agent Agnostic

The instructions of Spec of Record stay agnostic of which agent reads them. They are [`specs/AGENTS.md`](/specs/AGENTS.md), each registered skill and what Spec of Record adds to the project's root `AGENTS.md` ([`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File`](/specs/methodology/scope/what-spec-of-record-governs.md#the-rules-that-reach-a-file)). They use no vendor-specific instruction filename and no tool-specific directory, and they assume nothing about which model, CLI, or editor is running.

**The test.** Would anything new still make sense to an agent from a different vendor, or to a person reading it directly?

**What may serve one tool.** An opt-in helper or a project-local discovery setting may be written for one tool. Neither carries any instruction:
- The helper stands outside Spec of Record's scope and is named for the tool it serves. It wires that tool up to the agnostic content.
- The discovery setting lets an agent load the shared skills. It stays outside version control and outside the scope. A skill stays readable directly by an agent with no such setting.

**Naming a helper.** What Spec of Record adds to the root `AGENTS.md` may name the project's opt-in helpers and the tools they serve. Someone using such a tool then finds its helper. Naming them is no instruction written for one tool. Every instruction reads the same to an agent that runs no helper.
