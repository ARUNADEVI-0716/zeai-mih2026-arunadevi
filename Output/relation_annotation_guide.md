# Relation Annotation Guide

## Project
P03 - Space Mission Knowledge Graph

## Entity Types
- Mission
- Spacecraft
- Instrument
- Observable

## Relation Labels

### carries
Subject: Spacecraft
Object: Instrument
The spacecraft carries or hosts the instrument.

### measures
Subject: Instrument
Object: Observable
The instrument measures, detects or observes
the specified observable.

### unrelated
The ordered entity pair does not express
either target relation in the source text.

## Annotation Rules
- Preserve the original source text and URL.
- Maintain consistent entity IDs.
- Respect subject-object direction.
- Do not create unsupported positive relations.
- Keep gold labels separate from retrieval text.
- Only positive relations become graph edges.

## Dataset Split
- F01 Chandrayaan-3: Train
- F02 James Webb: Train
- F03 Hubble: Train
- F04 Perseverance: Validation
- F05 Aditya-L1: Test

## Dataset Summary
- Fact cards: 40
- Candidate pairs: 120
- Carries: 21
- Measures: 49
- Unrelated: 50
- Source families: 5
- Retrieved sources: 13

## Limitations
- Some source excerpts overlap.
- Some excerpts are clauses or table entries.
- Structural validation does not guarantee semantic accuracy.
- Manual annotation review is required.
