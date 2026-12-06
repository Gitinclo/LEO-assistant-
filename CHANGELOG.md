# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.2.0] - 2026-11-11

### Added
- **Real-Time Gemini 3.8 Flash Integration (`LeoCompanionEngine.kt` & `AppCheckInitializer.kt`)**:
  - Connected LEO chat directly to `Firebase.ai.generativeModel("gemini-3.8-flash")` with real-time token streaming (`sendMessageStream`), multi-turn history, and Firebase App Check initialization.
- **Train My AI Studio (`TrainAiScreen.kt`, `LeoTrainingEngine.kt`, `TrainingDao.kt`)**:
  - Built a 3-stage in-app fine-tuning studio: (1) Dataset Ingestion & Judge, (2) Hardware-Matched Unsloth 4-bit QLoRA Configurator, and (3) Side-by-Side Base vs. Trained Evaluator.
  - Added encrypted Room persistence for custom training profiles (`TrainingProfileEntity`) and Q&A pairs (`TrainingQaPairEntity`), plus live profile injection into LEO chat.
- **Dataset Ingestion Vault & Local Ollama Prompt Flow Orchestrator (`IngestedDocumentEntity.kt` & `OllamaDatasetOrchestrator.kt`)**:
  - Added Room database v4 table `ingested_documents` with Android Keystore AES-256-GCM encryption at rest and sliding-window document chunking (`DocumentIngestionChunker`, 1,400-char chunks with 180-char overlap).
  - Built `OllamaDatasetOrchestrator` to orchestrate local Ollama teacher prompts (`llama3.3`, `qwen2.5:14b`, `qwen2.5-coder:7b`), AI-as-a-Judge quality grading, and SHA-256 normalized question deduplication.
- **Autonomous 4-Phase Local Python ML Pipeline (`ml_pipeline/`)**:
  - Created `phase1_hardware_env.py`, `phase2_synthetic_dataset.py`, `phase3_qlora_trainer.py`, `phase4_evaluate_judge.py`, and `run_pipeline.py` with `--self-test` verification.
- **Message Sanitization & Keystore AES-256-GCM Utilities (`MessageValidator.kt` & `Aes256GcmCrypto.kt`)**:
  - Added control-character stripping, newline normalization, character limit enforcement (`4,000` chars), payload inspection, key rotation, and Room `@TypeConverter` support.

---

## [1.1.0] - 2026-11-09

### Added
- **AES-256-GCM Encrypted Room Persistence (`ChatMessageCrypto.kt`)**:
  - Implemented authenticated encryption (`AES/GCM/NoPadding`, 256-bit `AndroidKeyStore` key, 12-byte random IV per encryption, 128-bit authentication tag, and `sessionId` AAD context binding) for `ChatMessageEntity` and `ChatSessionEntity`.
- **Expanded Room Entity & DAO (`ChatMessageEntity.kt` & `ChatMessageDao.kt`)**:
  - Defined composite indices on `(session_id, created_at)` and `(session_id)`, plus batch insert, single-message lookup/deletion, session count, and reactive `Flow` history queries.
- **Input Bounds Validation Guardrails (`InputBoundsValidator.kt`)**:
  - Added strict character caps and role domain sanitization across `LeoRepository` and `LeoViewModel`, with clean `CancellationException` propagation.
- **In-App Legal, Security & Compliance Hub (`ComplianceDocsDialog.kt`)**:
  - Added an interactive 8-tab compliance and governance viewer inside `SettingsScreen` alongside an active AES-256-GCM encryption status badge.

---

## [1.0.1] - 2026-10-24

### Added
- **Automated CI Guardrails**:
  - Configured comprehensive GitHub Actions workflow (`.github/workflows/build.yml`) incorporating the four essential vibe coding guardrails: Linter/Static Analysis, Deprecation/Vulnerability auditing, Code Formatting check, and JVM Regression Tests.
- **Vibe Coding Process Guidelines**:
  - Documented the Architect-First Rule, Periodic Refactor Session checkpoints, and Rubber Duck Technique in `CONTRIBUTING.md` and `README.md`.

### Changed
- Removed `.env.example` environment variable entries so the application runs immediately with zero secret/API key prompts and unrestricted preview sharing.
- Refactored date helpers in `Models.kt` to use thread-safe UTC `SimpleDateFormat` and `Calendar` for seamless minSdk 24 compatibility and zero NewApi lint warnings.
- Cleaned up layout width modifiers in `ChatScreen.kt` and status bar color definitions in `MainActivity.kt`.

---

## [1.0.0] - 2026-10-24

### Added
- **Welcome Screen**:
  - Time-of-day dynamic greeting (*"Good morning."*, *"Good afternoon."*, *"Late night thoughts?"*).
  - 5 curated starter prompt chips to immediately spark reflection or writing.
  - Subtle organic botanical background illustration and ambient texture.
  - Bottom input bar routing directly to newly created chat sessions.
- **Chat Screen**:
  - Full multi-turn conversation UI with optimistic message rendering.
  - Animated 3-dot typing indicator (*"thinking…"*, *"here when you need"*).
  - Automatic session titling from initial user query and preview generation.
- **History Screen**:
  - Chronological conversation grouping (**TODAY**, **YESTERDAY**, **EARLIER**).
  - One-tap conversation resume and individual session deletion.
  - Pull-to-refresh and empty-state action button.
- **Settings Screen**:
  - Brand overview card with high-resolution avatar.
  - About section articulating the companion philosophy.
  - One-click "Clear all conversations" with transient feedback.
- **Persistence & Architecture**:
  - Local **Room Database** (`leo_ai_room.db`) with KSP code generation, DAOs, and reactive `Flow` queries for offline-first session and message storage.
  - Unidirectional data flow with Jetpack Compose, ViewModel, and StateFlow.
