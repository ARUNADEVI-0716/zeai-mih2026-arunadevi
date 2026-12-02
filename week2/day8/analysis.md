# Day 8 – Analysis and Learnings

## Features and Evidence Preparation

### Overview

During Day 8, I learned how to convert structured textual data into meaningful features that can be used for relation extraction and knowledge graph development. Unlike the previous day, which focused on collecting and validating data, today's work focused on preparing that data for further processing while preserving its original evidence.

## 1. Entity Aliases and Normalization

I understood that the same entity can appear under different names, abbreviations or variations in different documents.

For example, Chandra's Surface Thermophysical Experiment is also referred to as ChaSTE. Without proper alias handling, a system may incorrectly treat these names as separate entities.

I learned how case folding helps normalize textual variations and how an alias dictionary can connect different names to a consistent entity identity.

However, normalization alone is not sufficient when multiple entities share the same abbreviation.

## 2. Entity Ambiguity and Context

One important observation was that the same short name can refer to different entities.

For example, FGS refers to guidance instruments associated with both the James Webb and Hubble space telescopes. Similarly, Rover can refer to Pragyan or Perseverance.

I understood how mission context can help resolve such ambiguity. When sufficient context is unavailable, returning an ambiguous result is more reliable than selecting an entity without supporting evidence.

This is particularly important in knowledge graphs because incorrect entity resolution can introduce incorrect connections between nodes.

## 3. Mention Extraction and Character Offsets

I learned how regular expressions can be used to locate entity mentions within source sentences.

Character offsets represent the exact starting and ending positions of a mention. Python uses an inclusive starting position and an exclusive ending position.

For example, the mention ChaSTE was recovered using offsets 45 and 51.

Preserving these offsets makes it possible to trace extracted information back to the original text instead of relying only on normalized entity names.

I also understood that modifying or normalizing the original sentence before calculating offsets can affect evidence recovery.

## 4. Relation Feature Engineering

I learned how the relationship between two entities can be represented using features extracted from their surrounding text.

The features generated included entity types, mention order, character distance, lexical distance and intervening text.

For example, the phrase between an instrument and an observable may contain words such as "measure" or "detect", which can provide useful information for identifying their relationship.

I also understood the difference between character distance and lexical distance. Character distance counts the characters between mentions, while lexical distance counts the word tokens.

These features provide useful inputs for relation classification, but they do not independently prove that a relationship exists.

## 5. Handling Contextual Mentions

During mention extraction, two entities could not be recovered through exact name matching.

The source sentences expressed these entities using contextual phrases rather than their annotated names.

I handled these cases using separate contextual mappings and retained the matching method for auditing.

This helped me understand that real-world text does not always express information using consistent terminology. Exact matching is useful, but contextual understanding is also necessary.

Manual contextual mappings should be documented because they introduce interpretation that requires further review.

## 6. Data Leakage and Feature Selection

I understood the importance of separating predictive features from target labels and metadata.

The gold relation label represents the expected output of a future relation classification model. Including it as an input feature would allow the model to access the answer during training.

Similarly, identifiers and mission family information should be handled carefully because they may introduce unwanted shortcuts or dataset-specific patterns.

I learned how a feature dictionary helps distinguish predictive features, identifiers, metadata, evidence and audit information.

## 7. Evidence Traceability and Negative Testing

I verified evidence traces across five mission families by recovering entity mentions from their original character offsets.

I also deliberately modified one offset to check whether the validation function could identify an incorrect mention.

The function correctly detected the mismatch.

This helped me understand that testing should include both valid and invalid inputs. A validation function is more useful when it can demonstrate that it rejects incorrect data rather than only accepting correct data.

## 8. Reusable Functions and Modular Development

I converted the notebook-based feature extraction logic into a reusable Python module.

Initially, the notebook contained functions that were executed interactively. By moving these functions into a standalone module, the same processing logic could be executed without opening JupyterLab.

I also learned how command-line arguments make a script more flexible by allowing input and output paths to be specified during execution.

This approach improves maintainability and makes the implementation easier to integrate into future project stages.

## 9. Reproducibility and Version Control

I learned that obtaining the same number of rows does not necessarily mean that two datasets are identical.

To verify reproducibility, I compared the original and regenerated datasets using SHA-256 checksums and Pandas DataFrame comparison.

Both the feature dataset and evidence map produced identical checksums and matching contents.

I also understood the importance of maintaining source fingerprints, alias dictionary versions and feature snapshot versions. These details help identify which inputs and processing conventions were used to generate a particular dataset.

## Challenges Faced

### Contextual Entity Matching

Two annotated entities were not directly present in their source sentences. I resolved these cases using explicit contextual mappings while retaining their original evidence.

### Ambiguous Entity Names

Some aliases referred to multiple entities. I handled this by using mission family context and returning an ambiguous result when the context was insufficient.

### Variable Overwriting

During reusable module verification, an assertion failed because variables used for an earlier sample had been overwritten during full dataset processing.

I resolved this by explicitly selecting the original candidate pair and its corresponding evidence before comparing the results.

This helped me understand the importance of variable scope and notebook execution state.

## Key Observations

- Entity normalization and entity resolution are different processes.
- Context is important when multiple entities share the same alias.
- Original character offsets improve evidence traceability.
- Feature extraction should preserve the connection between structured data and source text.
- Target labels must remain separate from predictive features.
- Negative testing helps verify whether validation functions detect incorrect inputs.
- Reusable modules reduce dependence on interactive notebook execution.
- Reproducibility requires checking actual dataset contents rather than only row counts.
- Structural validation does not guarantee semantic correctness.

## Overall Learning

Day 8 helped me understand how raw textual evidence can be transformed into structured features for a knowledge graph. I gained practical experience in entity normalization, ambiguity handling, feature engineering, evidence validation, modular programming and reproducibility.

I also understood that preparing reliable data is not limited to extracting features. It involves maintaining source traceability, preventing data leakage, documenting assumptions and ensuring that the same outputs can be regenerated consistently.

The completed feature dataset provides a foundation for the upcoming graph construction and retrieval stages of the Space Mission Knowledge Graph project.
