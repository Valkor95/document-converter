# Iteration 6 — Automated platform checks

## Objective

Run the first conversion checks on all four target configurations.

## Prerequisite

Complete [First command-line conversion](005-cli.md).

## Planned changes

1. Configure [GitHub Actions](../wayfinder/decisions/08-tools.md) with the locked environment.
2. Run the path, validation, and conversion checks on the [planned runners](../wayfinder/decisions/10-versions.md).
3. Check formatting, lint rules, and types. Include the Python build when the build configuration is ready.

## Checks

Use a redistributable sample on each runner. Check that the same reference output passes on each system.

## Completion criteria

Record a result for each job. Resolve failures or document blockers before claiming platform compatibility. Native system checks remain separate.
