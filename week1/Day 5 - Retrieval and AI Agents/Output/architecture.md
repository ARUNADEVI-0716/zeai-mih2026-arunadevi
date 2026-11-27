# Project architecture and Day 6 handoff

Copy this file to Output/architecture.md. Replace the prompts with your project details.

**Project and user question** — Who needs the answer, and what exactly will they ask?

**Permitted data source** — Identify the collection, its size, and how another participant can locate an original record.

| Stage | Input | Action and output | How to check it |
| --- | --- | --- | --- |
| 1. Load sources | Which file or record? | Which fields and IDs will you retain? | How will you detect a missing source or duplicate ID? |
| 2. Prepare evidence | Which text or measurements? | How will you form source cards or features? | How will you trace an item to its origin? |
| 3. Retrieve or predict | Which question or example? | Which baseline and comparison will you run? | What metric or expected ID will you check? |
| 4. Produce an answer | Which scores or passages? | What output will the user receive? | How will you distinguish an answer from an evidence gap? |
| 5. Verify and record | Which output and source IDs? | What result, trace and failure status will you save? | How can a second person replay one result? |

**One failure path** — Give the triggering input, the stop condition, the message the user sees, and the record saved in the trace.

**Strongest current test** — Give a case name, expected result, observed result and a pointer to the saved evidence.

**First Day 6 component** — Name one small part of the design to build first.

**Acceptance check** — State the input, the exact observable output, and the condition for passing. Example: all top-three IDs for a known question resolve to saved passages, and a missing ID produces an unknown_id trace.

**One unresolved question** — What needs a decision or more evidence? Who can answer it, or what test will you run?
