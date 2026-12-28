# Iteration 11 — Engine evaluation and first-version review

## Objective

Decide whether the candidate meets the first-version requirements.

## Prerequisite

Complete [Offline multilingual recognition](010-ocr.md).

## Planned changes

1. Collect representative scans and agree on error limits before accepting results.
2. Run the [acceptance plan](../wayfinder/decisions/05-checks.md) on the same samples and hardware for each candidate under review.
3. Review native platform results, model redistribution terms, and the remaining risks with the developer.

## Checks

Record both OCR error rates for all seven scan conditions. Measure CPU-only use on an 8 GB computer. Record five cold and five warm runs separately, including all results, minima, medians, and maxima.

## Completion criteria

Record the developer’s engine decision and evidence for each requirement. If a requirement fails, record the corrective work and repeat affected checks before approval.
