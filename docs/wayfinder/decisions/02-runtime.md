---
parent: converter
created: "27.12.2026"
labels: ["wayfinder:grilling"]
status: closed
closed: "28.12.2026"
assignee: Valkor95
---
# Runtime and offline operation

## Question

Which platform, hardware, offline operation, and Python version policies must guide dependency selection?

## Offline operation — 27.12.2026

The developer approved the [offline requirements](../../../REQUIREMENTS.md#first-version).
Initial setup must provide all models necessary for conversion.
Include a scanned PDF in acceptance checks with the network disconnected.
Keep this decision open until we agree on the runtime and hardware limits.

## Hardware requirements — 28.12.2026

The developer approved [CPU-only operation](../../../REQUIREMENTS.md#first-version) to support computers without a dedicated GPU.
Conversion can take longer on less powerful computers.
For each target operating system, include an offline OCR check without GPU acceleration or GPU-specific dependencies.

## Memory target — 28.12.2026

The developer selected [8 GB of system RAM](../../../REQUIREMENTS.md#first-version) as the minimum target.
To verify this target, measure peak memory use during CPU-only conversion of representative PDFs on a computer with 8 GB of RAM.
Include scanned documents in the sample.

## Platform support — 28.12.2026

The developer approved the [first-version platforms](../../../REQUIREMENTS.md#first-version-platforms).
The original plan included both Mac processor families. The [platform review](06-engine.md#platform-review--28122026) led to the decision to defer Intel Mac support.
Check Python and compiled dependencies on each configuration before specifying exact operating system versions.
If a required configuration fails a compatibility check, discuss alternatives before changing the support policy.

## Resolution — 28.12.2026

The developer approved the [Python version policy](../../../REQUIREMENTS.md#first-version).
One compatible stable release keeps the runtime consistent across all required configurations.
An incompatible dependency can exclude a newer Python release.
The [Python and operating system versions](10-versions.md) decision requires a compatibility review.
