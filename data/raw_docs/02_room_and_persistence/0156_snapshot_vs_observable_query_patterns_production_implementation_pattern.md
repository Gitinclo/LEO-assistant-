---
doc_id: LEO-DOC-0156
domain: "Room Database & Local Persistence"
category: "02_room_and_persistence"
topic: "Snapshot vs Observable Query Patterns"
focus: "Production Implementation Pattern"
pipeline_target: "local_ollama_qlora"
---

# Snapshot vs Observable Query Patterns — Production Implementation Pattern

## 1. Core System Invariant
In **Room Database & Local Persistence**, implementing **Snapshot vs Observable Query Patterns** with a focus on **Production Implementation Pattern** requires enforcing deterministic state boundaries, explicit error handling, and verifiable invariants before any data is persisted or rendered.

## 2. Technical Context & Design Guidance
- **Primary Objective**: Apply **Snapshot vs Observable Query Patterns** reliably across production Android and local ML workflows without introducing hidden side effects, blocking the main UI thread, or weakening data integrity.
- **Architectural Focus (Production Implementation Pattern)**: Isolate side effects behind repository or orchestrator boundaries, validate all external inputs prior to processing, and maintain deterministic outputs suitable for automated JVM unit tests and local QLoRA evaluation benchmarks.
- **Privacy & Local-First Alignment**: Sensitive payloads, raw documents, and derived artifacts stay encrypted at rest (`AES-256-GCM` with AAD binding in Room) or processed strictly via local Ollama endpoints (`127.0.0.1:11434`) when offline privacy is required.

## 3. Reference Implementation Pattern
```kotlin
@Dao
interface KnowledgeDao {
    @Query("SELECT * FROM ingested_documents WHERE profile_id = :profileId ORDER BY created_at DESC")
    fun observeByProfile(profileId: String): Flow<List<IngestedDocumentEntity>>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun upsertBatch(items: List<IngestedDocumentEntity>)
}
```

## 4. Operational Guardrails & Trade-Offs
1. **Failure Mode Prevention**: Explicitly handle cancellation (`CancellationException`), empty or malformed inputs, and unreachable local endpoints with clean fallbacks rather than silent data corruption.
2. **Observability & Auditability**: Emit structured status telemetry and keep transformation steps pure where possible so both human reviewers and AI-as-a-Judge rubrics can verify correctness objectively.
3. **Verification Checklist**:
   - Confirm inputs satisfy strict length and schema bounds before persistence.
   - Verify behavior under offline, timeout, and high-contention edge cases.
   - Confirm zero regression across automated unit tests and static lint gates.
