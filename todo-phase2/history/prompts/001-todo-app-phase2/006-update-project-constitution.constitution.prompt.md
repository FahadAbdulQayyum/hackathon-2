---
id: 6
title: Update Project Constitution
stage: constitution
date: 2026-01-10
surface: agent
model: gemini-pro
feature: 001-todo-app-phase2
branch: 001-todo-app-phase2
user: unknown
command: /sp.constitution "# Project Constitution – Phase 2 Todo Application..."
labels: ["constitution", "todo-app"]
links:
  spec: specs/001-todo-app-phase2/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
  - .specify/templates/plan-template.md
tests:
  - none
---

## Prompt

/sp.constitution # Project Constitution – Phase 2 Todo Application

## 1. Architectural Principles
- The system MUST follow a strict Client–Service–Repository architecture.
- The CLI Client MUST NOT contain business logic.
- The CLI Client MUST NOT access the Repository directly.
- The Service layer is the single source of truth for all business rules.
- The Repository layer MUST remain a passive data store.

## 2. Responsibility Boundaries
- Validation logic MUST exist only in the Service layer.
- The Repository MUST NOT validate input or enforce rules.
- The CLI MUST only translate user input into service calls and display results.

## 3. Simplicity & Scope Control
- No features beyond those explicitly defined in the specification are allowed.
- No persistence beyond in-memory storage is permitted.
- No external libraries or frameworks may be introduced.

## 4. Error Handling Principles
- All errors MUST be deterministic and reproducible.
- Error messages MUST be user-readable and descriptive.
- Error handling MUST be performed in the Service layer.

## 5. Code Quality Rules
- Code MUST be readable and minimally complex.
- Each module MUST have a single responsibility.
- Duplication MUST be avoided unless explicitly justified.

## 6. AI Behavior Constraints
- AI MUST follow the specification exactly.
- AI MUST NOT introduce inferred or assumed requirements.
- When ambiguity exists, AI MUST defer to the constitution.

## Response snapshot

I have updated the project constitution to version 1.0.0, incorporating the provided principles. The `plan-template.md` was also updated to reflect the new constitution's "Constitution Check" section. Other templates (`spec-template.md`, `tasks-template.md`) were reviewed and found to not require updates.

## Outcome

- ✅ Impact: Updated the project constitution, addressing the CRITICAL issue identified in the analysis report.
- 🧪 Tests: No tests were run.
- 📁 Files: 
  - `.specify/memory/constitution.md`
  - `.specify/templates/plan-template.md`
- 🔁 Next prompts: Continue with further development or re-run analysis to verify alignment.
- 🧠 Reflection: The process of updating the constitution highlights its importance for guiding consistent development and enabling automated quality checks.

## Evaluation notes (flywheel)

- Failure modes observed: None.
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): n/a
- Next experiment (smallest change to try): n/a
