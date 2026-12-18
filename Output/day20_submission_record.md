# Final Submission

## Intern and assigned project ID

- Intern: Arunadevi M
- Project ID: P03
- Project: Space Mission Knowledge Graph
- Candidate: P03_D18_final_v1

## Frozen revision or release tag

- Release revision: 11f0de398c9164e569c18f999a8a54020c87246d
- Release tag: P03-v1.0.0

## Final archive filename and submission location

- Filename: P03_Space_Mission_Knowledge_Graph_Final_Release.zip
- Local archive: Output/P03_Space_Mission_Knowledge_Graph_Final_Release.zip
- Archive size: 2.63 MB
- SHA256: e1c017039bb59f82c4d350be44e6ec29b1356f8a7f216719fc17931a6532f01a
- Submission location: Pending confirmation

## Demo evidence

### Normal case — D19_DEMO001

Question: Which instrument on Vikram measures lunar temperature?

Answer: ChaSTE

Status: supported_candidate

Reasoning:
Vikram -> carries -> ChaSTE -> measures -> Lunar temperature

Evidence IDs: SENT005 and SENT001

Both source passages are included in the output.

### Difficult case — D19_DEMO002

Removed second edge: BE002

Answer: Insufficient evidence

Status: insufficient_evidence

The system correctly rejected the incomplete reasoning path.

## Clean-run command and observed result

python Output/run_day19_release.py --input Output/day19_sample_input.json --output Output/day19_observed_output.json

- Clean-environment rehearsal: PASS
- Fresh folder replay: PASS
- Final archive replay: PASS
- Exact output agreement: 2/2
- Demonstration validation: 10/10
- Frozen asset integrity: 24/24
- Complete two-hop development answers: 4/4

The two-hop metric denominator includes all four
registered two-hop development questions.

## Outstanding limitations

- Restricted natural-language question patterns.
- Original Day 6 questions require structured input
  or backend validation.
- Limited annotated mission dataset.
- Heuristic semantic validation.
- No carries examples in the sealed relation partition.
- Complete sealed two-hop evaluation unavailable.
- Unsupported sealed retrieval rejection not evaluated.
- UI and retrieval-index rebuilding were outside
  the clean replay scope.
- Source redistribution permissions remain unverified.

## Submitted on

Pending actual submission.

## Release status

Verified and ready for submission.
