# [PROJECT_NAME] Constitution
<!-- Example: Spec Constitution, TaskFlow Constitution, etc. -->

## Core Principles

### [PRINCIPLE_1_NAME]
<!-- Example: I. Library-First -->
[PRINCIPLE_1_DESCRIPTION]
<!-- Example: Every feature starts as a standalone library; Libraries must be self-contained, independently testable, documented; Clear purpose required - no organizational-only libraries -->

### [PRINCIPLE_2_NAME]
<!-- Example: II. CLI Interface -->
[PRINCIPLE_2_DESCRIPTION]
<!-- Example: Every library exposes functionality via CLI; Text in/out protocol: stdin/args → stdout, errors → stderr; Support JSON + human-readable formats -->

### [PRINCIPLE_3_NAME]
<!-- Example: III. Test-First (NON-NEGOTIABLE) -->
[PRINCIPLE_3_DESCRIPTION]
<!-- Example: TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced -->

### [PRINCIPLE_4_NAME]
<!-- Example: IV. Integration Testing -->
[PRINCIPLE_4_DESCRIPTION]
<!-- Example: Focus areas requiring integration tests: New library contract tests, Contract changes, Inter-service communication, Shared schemas -->

### [PRINCIPLE_5_NAME]
<!-- Example: V. Observability, VI. Versioning & Breaking Changes, VII. Simplicity -->
[PRINCIPLE_5_DESCRIPTION]
<!-- Example: Text I/O ensures debuggability; Structured logging required; Or: MAJOR.MINOR.BUILD format; Or: Start simple, YAGNI principles -->

## [SECTION_2_NAME]
<!-- Example: Additional Constraints, Security Requirements, Performance Standards, etc. -->

[SECTION_2_CONTENT]
<!-- Example: Technology stack requirements, compliance standards, deployment policies, etc. -->

## [SECTION_3_NAME]
<!-- Example: Development Workflow, Review Process, Quality Gates, etc. -->

[SECTION_3_CONTENT]
<!-- Example: Code review requirements, testing gates, deployment approval process, etc. -->

## Governance
<!-- Example: Constitution supersedes all other practices; Amendments require documentation, approval, migration plan -->

<!--
Sync Impact Report

- Version change: TEMPLATE -> 1.0.0
- Modified principles: (new constitution created) - added 5 core principles
- Added sections: Constraints & Security Requirements; Development Workflow & Quality Gates
- Removed sections: none
- Templates requiring updates: ✅ .specify/templates/plan-template.md
													 ✅ .specify/templates/spec-template.md
													 ✅ .specify/templates/tasks-template.md
- Follow-up TODOs: RATIFICATION_DATE set as TODO(RATIFICATION_DATE)
-->

# ff-luck Constitution

## Core Principles

### I. Spec-First Design
All meaningful work MUST start with a written feature specification (`spec.md`) that
includes: prioritized user stories, independent acceptance tests, and measurable
success criteria. A spec is the authoritative source used to generate the plan and
tasks; no implementation work may begin until a plan referencing the spec exists
and the Constitution Check (see Plan template) passes.

Rationale: Prioritizing a spec ensures work is independently testable, traceable,
and minimizes rework caused by ambiguous requirements.

### II. Text/CLI-First Interfaces
Libraries and services SHOULD expose a deterministic, text-based interface (CLI or
text/protobuf/JSON APIs) for automation, debugging, and integration. Interfaces
MUST document input/output formats and error semantics in the spec.

Rationale: Text-first interfaces simplify testing, debugging in CI, and enable
automation across platforms and tooling.

### III. Test-First (NON-NEGOTIABLE)
Tests MUST be authored before implementation. For every user story, at least one
independent test (unit, contract, or integration as appropriate) MUST be present
in the spec and must FAIL initially. Implementation begins only after failing
tests exist and are reviewed.

Rationale: Writing tests first reduces regressions, clarifies requirements, and
enforces observable correctness from the outset.

### IV. Integration & Contract Testing
Critical cross-component behavior (contracts, shared schemas, inter-service
communication) MUST be covered by integration or contract tests. Contract tests
MUST be run in CI and included in the acceptance criteria for any change that
touches public contracts.

Rationale: Contracts are the public promises between components. Verifying them
prevents latent failures when components evolve independently.

### V. Observability & Semantic Versioning
All production code MUST emit structured logs and sufficient traces/metrics to
debug functional and performance issues. Releases MUST follow semantic
versioning (MAJOR.MINOR.PATCH). Breaking changes require a MAJOR bump and a
documented migration plan in the associated spec/plan.

Rationale: Observability reduces time-to-resolution for incidents; semantic
versioning makes compatibility guarantees explicit.

## Constraints & Security Requirements

Technology choices (language, runtime, and primary frameworks) SHOULD be
declared in the implementation plan. Security and compliance requirements that
apply to the repository (e.g., data residency, encryption, audit logging) MUST
be recorded in the spec and the plan. When in doubt, raise the requirement as a
Constitution Check violation and address it before implementation.

## Development Workflow & Quality Gates

- All work MUST follow the Spec → Plan → Tasks → Implementation flow.
- The `Constitution Check` in `plan.md` is mandatory and MUST verify:
	- A spec exists with acceptance tests and success criteria.
	- Tests for P1 stories are present and written-first (fail before implementation).
	- CI configuration includes contract/integration gates where applicable.
- Code reviews MUST validate constitution compliance (tests present, spec linked,
	and migration plan for breaking changes).

## Governance

Amendments to this constitution require a documented proposal (PR) describing the
change, rationale, and migration steps for affected artifacts. A constitutional
amendment MUST be approved by at least two project maintainers or code owners
and merged via the normal PR process. Emergency fixes to governance (rare)
require the same documentation plus a follow-up retrospective.

Versioning policy for the constitution:

- PATCH: Wording clarifications, typo fixes, or non-semantic refinements.
- MINOR: Adding a principle or materially expanding guidance without removing
	existing principles.
- MAJOR: Removing or redefining an existing principle in a way that is
	backward-incompatible for generated artifacts (plans/tasks/specs).

**Version**: 1.0.0 | **Ratified**: TODO(RATIFICATION_DATE) | **Last Amended**: 2025-10-21
