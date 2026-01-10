<!-- Sync Impact Report:
Version change: [CONSTITUTION_VERSION_OLD] -> 1.0.0
List of modified principles:
- [PRINCIPLE_1_NAME] -> Architectural Principles
- [PRINCIPLE_2_NAME] -> Responsibility Boundaries
- [PRINCIPLE_3_NAME] -> Simplicity & Scope Control
- [PRINCIPLE_4_NAME] -> Error Handling Principles
- [PRINCIPLE_5_NAME] -> Code Quality Rules
- [PRINCIPLE_6_NAME] -> AI Behavior Constraints
Added sections: None
Removed sections: None
Templates requiring updates:
- .specify/templates/plan-template.md: ⚠ pending
- .specify/templates/spec-template.md: ⚠ pending
- .specify/templates/tasks-template.md: ⚠ pending
- .specify/templates/commands/*.md: ⚠ pending
Follow-up TODOs: None
-->
# Phase 2 Todo Application Constitution

## Core Principles

### 1. Architectural Principles
The system MUST follow a strict Client–Service–Repository architecture.
The CLI Client MUST NOT contain business logic.
The CLI Client MUST NOT access the Repository directly.
The Service layer is the single source of truth for all business rules.
The Repository layer MUST remain a passive data store.

### 2. Responsibility Boundaries
Validation logic MUST exist only in the Service layer.
The Repository MUST NOT validate input or enforce rules.
The CLI MUST only translate user input into service calls and display results.

### 3. Simplicity & Scope Control
No features beyond those explicitly defined in the specification are allowed.
No persistence beyond in-memory storage is permitted.
No external libraries or frameworks may be introduced.

### 4. Error Handling Principles
All errors MUST be deterministic and reproducible.
Error messages MUST be user-readable and descriptive.
Error handling MUST be performed in the Service layer.

### 5. Code Quality Rules
Code MUST be readable and minimally complex.
Each module MUST have a single responsibility.
Duplication MUST be avoided unless explicitly justified.

### 6. AI Behavior Constraints
AI MUST follow the specification exactly.
AI MUST NOT introduce inferred or assumed requirements.
When ambiguity exists, AI MUST defer to the constitution.

## Governance
This Constitution supersedes all other practices. Amendments require explicit documentation, approval, and a migration plan. All Pull Requests/reviews MUST verify compliance with these principles. Complexity must be justified by business value.

**Version**: 1.0.0 | **Ratified**: 2026-01-10 | **Last Amended**: 2026-01-10