# 0001: Let the model pick tools in a loop

**Context.** The first version asked the model for a complete JSON plan, then an execution engine ran it. The plan
was made before anything was known about the failure, so it always ran the same five steps. The engine had to guess
which pod later steps meant, and the plan format needed its own parser and request types.

**Decision.** A LangGraph loop: the model calls one or more tools, reads the results and decides again. Code sets the
limits: at most six rounds, then it must write the report. The report is a separate step with a fixed schema.

**Consequences.** Each step can use what the last one found, for example searching the runbooks for the exact failure.
The path differs between runs, so tests check the rules of the loop, and `evals/run.py` checks the real model.
