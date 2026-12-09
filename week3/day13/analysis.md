# Day 13 – Integrate Project Inference

## Objective

The objective of today's task was to connect the previously trained model and graph reasoning component into a single inference pipeline that returns answers with supporting evidence.

## Task 1 – Input and Output Structure

I defined the required input and output fields for the inference pipeline. Each input contains a record ID, question, spacecraft ID and observable IDs.

I also added input validation to identify missing required fields and return a proper error message instead of proceeding with an incomplete input.

## Task 2 – Pipeline Integration

I loaded the previously trained linear model and connected it with the graph reasoning component developed on Day 12.

The model predicted 18 relationships from 26 development candidate pairs. After graph validation, 16 relationships were accepted and two invalid relationships were rejected.

I created a standalone inference script that returns answers along with graph paths, evidence IDs and source passages.

## Task 3 – Execution Tracing and Validation

I tested the pipeline using three different scenarios:

- Valid input with both graph relationships available.
- Input with a missing required field.
- Input with a missing second graph relationship.

The valid input returned ChaSTE with both supporting source passages. The missing-field input returned an invalid input message, while the missing-edge input returned insufficient evidence.

I also verified that the original graph remained unchanged after the missing-edge experiment.

## Task 4 – Reproducibility

I saved the three example records and their expected outputs in examples.jsonl.

I created a standalone replay script and verified that all three examples produced the same expected outputs without opening the notebook.

I also verified the previous artifact fingerprints and sealed test file checksums.

## Results

| Validation | Result |
|---|---|
| Development candidate pairs | 26 |
| Predicted relationships | 18 |
| Accepted graph relationships | 16 |
| Rejected graph relationships | 2 |
| Test scenarios passed | 3/3 |
| Execution trace records | 21 |
| Standalone replay matches | 3/3 |
| Complete two-hop development answers | 4/4 |
| Two-hop evidence coverage | 100% |
| Sealed test integrity | PASS |

## Challenges Faced

During the final validation, the sealed test file was not found inside the project repository.

I identified that the original sealed files were stored separately in the Day 9 folder. I corrected the file path and successfully verified both the sealed query and model partition checksums without using their contents for evaluation.

## What I Learned

I understood how individually developed components can be connected into a complete inference pipeline.

I also learned how input validation, model prediction, graph reasoning and evidence retrieval work together to generate reliable answers.

Testing missing fields and missing relationships helped me understand the importance of preventing unsupported answers.

I learned how to make a pipeline reproducible using saved examples, expected outputs and standalone scripts.

## Limitations

- The pipeline currently requires structured entity IDs.
- The development evaluation contains only four structured two-hop questions.
- Complete evidence coverage does not guarantee semantic answer accuracy.
- Sealed test data was not used for evaluation.
- Sealed semantic review remains pending confirmation.

## Conclusion

I successfully integrated the trained model and graph reasoning component into a complete inference pipeline. All three test scenarios passed, and the standalone script reproduced the expected outputs.

All four assigned tasks were completed and validated successfully.
