# Iteration 1 — Project setup

## Objective

Reproduce the development environment from a clean checkout.

## Prerequisite

Use the [approved tools](../wayfinder/decisions/08-tools.md) and [initial versions](../wayfinder/decisions/10-versions.md).

## Planned changes

1. Configure uv, CPython 3.14.11, and the development dependencies.
2. Record the Python version and dependency lock file. Exclude the local virtual environment from Git.
3. Configure pytest, Ruff, and mypy in the project settings.

## Checks

Create a fresh environment from the lock file. Check the interpreter version and the availability of all three development tools.

## Completion criteria

A second setup uses the same versions without changing the lock file.
