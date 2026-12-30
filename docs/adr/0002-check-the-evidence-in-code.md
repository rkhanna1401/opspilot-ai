# 0002: Check the evidence in code, not in the prompt

**Context.** A model can write a convincing root cause with invented evidence. Asking it not to is not a control.

**Decision.** Each piece of evidence is a quote plus the tool it came from. Code keeps a quote only if that tool's
output really contains it, ignoring differences in spacing. Runbooks are kept only if the search returned them. A
report with no surviving evidence is set to low confidence, and the page says to treat it as a guess.

**Consequences.** Tools return plain text, so that quotes can match exactly. The check proves that a quote is real, not
that the conclusion drawn from it is right: an engineer still decides.
