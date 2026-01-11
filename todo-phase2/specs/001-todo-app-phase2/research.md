# Research for Phase 2 Todo Application

## Phase 0: Outline & Research

**Decision**: Implement file-based JSON storage for todo persistence.
**Rationale**: The user explicitly requested data persistence between application invocations, which conflicted with the initial "in-memory only" constraint. File-based JSON storage was chosen as the most minimal approach to satisfy the persistence requirement while adhering as closely as possible to the "no external libraries" and "no database" constraints (interpreted as no traditional relational or NoSQL database). This approach uses Python's standard `json` module.
**Alternatives considered**:
-   Strictly adhere to "in-memory only": Rejected as it did not meet the user's explicit persistence requirement.
-   Introduce a full database (e.g., SQLite): Rejected due to the "no database" constraint and the desire for simplicity.
-   Use Python's `pickle` module: Rejected in favor of JSON for human-readability and broader compatibility.