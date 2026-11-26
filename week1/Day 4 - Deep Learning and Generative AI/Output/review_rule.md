# Answer Review Rule

## Mode
Offline candidate review.

## Acceptance Criteria
Accept a factual answer only if:
- The requested fact is available in the evidence.
- The exact value matches the requested field.
- The cited card ID is correct.
- The original source locator is verified.
- Exact supporting words can be identified.

## Handling Incorrect or Unsupported Answers
- Wrong field: Reject and verify the requested field.
- Missing citation: Reject until a valid citation is provided.
- Incorrect citation: Verify and correct the source reference.
- Unsupported question: Return "Insufficient evidence".

## Example from Prompt Log
Trial: B
Question: When is payment due for invoice Z17?
Answer: Friday [P01]
Card ID: P01
Original locator: mock_sources.md / INV-Z17
Supporting words: Invoice Z17 is due Friday.
Judgment: Supported.

## Unsupported Example
Trial: B-unsupported
Question: What is the bank account number for Z17?
Actual response: Insufficient evidence
Judgment: Correct abstention.
Reason: Neither P01 nor P02 contains the bank account number.

## Selected Prompt
Answer with the exact value and its card ID in brackets.
If the cards lack it, say Insufficient evidence.
