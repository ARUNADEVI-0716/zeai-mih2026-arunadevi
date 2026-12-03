# Day 9 - Analysis and Learnings

## Graph Data Splits and Search Indexes

### Overview

During Day 9, I learned how to prepare structured datasets for
fair model evaluation and evidence retrieval. The previous day
focused on generating relation features, while today's work
focused on dataset separation, search methods, leakage prevention
and reproducibility.

## 1. Mission-Family Grouped Splitting

I understood that randomly splitting individual records may
allow related information from the same mission to appear in
both training and evaluation datasets.

This can lead to misleading evaluation results because the
model may already be familiar with related information.

I grouped the records by mission family and assigned each
family to a separate partition.

Three mission families were used for training, Chandrayaan-3
was used for development and Aditya-L1 was reserved for sealed
testing.

This helped me understand the importance of group-based
splitting when dataset records are related.

## 2. Training, Development and Test Sets

I learned the different purposes of the three dataset partitions.

The training set is used to learn model parameters. The
development set is used to evaluate and improve the model
during implementation. The sealed test set is reserved for
final evaluation.

The test judgments should not be used to tune the model or
select retrieval settings.

I also understood that a test partition should represent
unseen data rather than simply contain randomly selected rows.

## 3. Class Distribution and Missing Classes

While examining the dataset partitions, I observed that the
sealed Aditya-L1 partition contained measures and unrelated
examples but no carries examples.

This helped me understand that grouped splitting does not
always produce balanced class distributions.

Instead of moving related records between partitions, I
preserved mission-family separation and documented the
missing class.

The sealed partition cannot independently evaluate the
model's ability to predict carries relationships.

## 4. Lexical Retrieval Using TF-IDF

I learned how TF-IDF represents text using the importance
of words within a document collection.

Term frequency measures how frequently a term appears in
a document. Inverse document frequency reduces the importance
of terms that occur frequently across many documents.

I fitted the TF-IDF vocabulary using training sentences only
and transformed all 40 eligible fact sentences.

The resulting lexical matrix contained 40 rows and 513
features.

This method is useful for exact keyword matching, but it
can struggle with unfamiliar words and paraphrased questions.

## 5. Dense Retrieval and Sentence Embeddings

I learned how Sentence Transformers convert sentences into
numerical vectors that represent semantic information.

I used the all-MiniLM-L6-v2 model to generate 384-dimensional
embeddings for the fact sentences.

Unlike lexical retrieval, dense retrieval can identify
similar meanings even when the exact words are different.

I also understood how embedding normalization allows
similarity comparisons using vector dot products.

## 6. Evidence-ID Alignment

Both search indexes were created using the same eligible
fact sentences in the same order.

I learned that an embedding or lexical vector is not useful
for source-backed retrieval unless it can be mapped back to
its original evidence.

The source manifests preserve evidence IDs, card IDs,
mission families, source URLs and index row positions.

This makes the retrieved results traceable to their original
source sentences.

## 7. Retrieval Evaluation Metrics

I learned how to evaluate retrieval systems using Hit@1,
Hit@3 and Mean Reciprocal Rank.

Hit@1 measures whether the first retrieved result contains
acceptable evidence.

Hit@3 measures whether at least one acceptable evidence
sentence appears among the first three retrieved results.

Mean Reciprocal Rank considers the position of the first
relevant result and rewards systems that retrieve relevant
evidence earlier.

On the eight answerable development queries, dense retrieval
achieved 100% Hit@3 compared with 62.5% for lexical retrieval.

However, these results are limited to the current development
dataset and do not establish performance on unseen missions.

## 8. Direct and Two-Hop Relationships

I understood the difference between direct and two-hop
relationships in a knowledge graph.

For example:

Vikram -> carries -> ChaSTE

ChaSTE -> measures -> Thermal conductivity and temperature

A direct question requires evidence for one relationship.
A two-hop question requires evidence supporting the complete
relationship chain.

Retrieving only one relevant sentence may be sufficient for
a retrieval hit but insufficient for answering a two-hop
question.

The conditional two-hop evidence coverage was 25% for lexical
retrieval and 75% for dense retrieval.

These judgments depend on the mission-context mappings used
to connect spacecraft and instrument names.

## 9. Near-Miss Analysis

I examined cases where the retrieved evidence was related
to the question but did not fully answer it.

For the ChaSTE development question, the lexical vocabulary
covered only 18.18% of the analyzed query terms.

The term ChaSTE was absent from the training vocabulary.

This helped me understand the limitations of fitting a
lexical vocabulary using a small training dataset.

Another observation was that dense retrieval could recover
partial evidence for a two-hop question without retrieving
the complete supporting relationship chain.

## 10. Data Leakage and Gold Relation Labels

I learned that gold relation labels represent the expected
outputs of a relation extraction model.

Providing these labels directly as predictive features
would allow the model to access the answer instead of
learning from the available evidence.

I inspected the feature-generation code and rebuilt the
feature dataset after removing the relation column from
the candidate-pair input.

All 120 regenerated feature rows matched the original
feature dataset.

This demonstrated direct independence from the gold relation
column during feature generation.

However, manually supplied entity annotations and contextual
mappings still require further review.

The predicted graph must also be audited after baseline
relation extraction to ensure that held-out gold edges are
not directly copied into the graph.

## 11. Sealed Evaluation and SHA-256

I learned how a sealed evaluation set helps preserve the
integrity of final testing.

The private test questions and judgments were maintained
outside the working repository.

I used SHA-256 to calculate a fingerprint of the sealed
evaluation file. The fingerprint allows changes to the
file to be detected without publishing its contents.

I also understood that a checksum verifies integrity but
does not encrypt or protect the confidentiality of a file.

Git ignore rules were added to reduce the risk of
accidentally committing private evaluation files.

## 12. Reproducibility and Frozen Manifests

I learned how a manifest can record dataset versions,
partition assignments, source fingerprints, index settings
and evaluation metadata.

The split_index.json file acts as the main reference for
the frozen Day 9 dataset and search indexes.

I independently reconstructed all 120 partition assignments
using the recorded mission-family mapping.

I also rebuilt both search indexes and compared their
matrices, source manifests and fact-sentence corpus.

All seven index reproducibility checks passed, and the
maximum dense embedding difference was 0.0.

These results demonstrate reproducibility in the current
environment. Exact reproducibility across environments
requires additional dependency and model revision control.

## Challenges Faced

### Missing Relation Class

The sealed partition did not contain carries examples.
I preserved mission-family isolation and documented this
limitation rather than changing the partition artificially.

### Unseen Vocabulary

Some mission-specific terms were absent from the lexical
training vocabulary. I reviewed the affected retrieval
results and compared them with dense retrieval.

### Partial Two-Hop Evidence

Some retrieved sentences supported only one part of a
relationship chain. I evaluated complete two-hop coverage
separately from ordinary retrieval hits.

### Preventing Evaluation Leakage

I separated model inputs from gold relation labels and
kept private evaluation questions outside the search indexes
and working repository.

### Reproducibility

I verified actual file fingerprints, partition assignments,
matrix values and source manifests instead of relying only
on matching row counts.

## Key Observations

- Group-based splitting reduces overlap between related records.
- Balanced classes and group isolation are different objectives.
- Lexical retrieval depends on the available vocabulary.
- Dense retrieval can identify semantic similarities.
- Search indexes must preserve links to original evidence.
- Retrieval success does not guarantee answer correctness.
- Two-hop questions require complete supporting evidence.
- Gold relation labels must remain separate from model inputs.
- SHA-256 verifies integrity rather than confidentiality.
- Reproducibility requires comparing actual output contents.
- Structural validation does not guarantee semantic correctness.

## Overall Learning

Day 9 helped me understand how to prepare reliable dataset
partitions and implement different evidence retrieval methods.

I gained practical experience in grouped data splitting,
TF-IDF, sentence embeddings, similarity-based retrieval,
evaluation metrics, leakage prevention and reproducibility.

I also understood the importance of documenting limitations
instead of treating successful automated checks as proof that
every aspect of a system is correct.

The completed dataset partitions and search indexes provide
the foundation for baseline relation extraction on Day 10.
