---
name: engineering-debugging
description: Investigate unexpected failures with an unknown cause, regressions, or recurring/flaky failures. Not for obvious typos, known fixes, or routine command errors.
---
# Evidence-driven debugging

- Establish the expected and observed behavior; reproduce the failure or record why not.
- Separate environment/tool failures from product defects. Read targeted traces,
  relevant code, and preceding changes; distinguish observations from hypotheses.
- Test the cheapest discriminating hypothesis first. Independent deterministic
  probes can run together. Change one causal factor at a time where practical.
- Fix the cause within the requested scope; avoid masking errors or speculative edits.
- Verify the original failure and relevant existing behavior. Add a regression test
  when it would prevent recurrence; explain when impractical.
- If blocked, report evidence, uncertainty, and the next useful discriminating step.
