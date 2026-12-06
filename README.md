# LEO AI — Companion & Local LLM Fine-Tuning Studio

[![Build Status](https://img.shields.io/badge/build-passing-brightgreen)](#building--running)
[![Room Database](https://img.shields.io/badge/Room%20v4-AES--256--GCM%20Encrypted-2E7D32)](#security--encryption-architecture)
[![Firebase AI Logic](https://img.shields.io/badge/Gemini-3.8%20Flash%20Streaming-4285F4)](#key-features)
[![Local QLoRA](https://img.shields.io/badge/Unsloth%20%2B%20Ollama-4--Bit%20QLoRA%20Pipeline-C86A51)](#autonomous-4-phase-local-ml-pipeline-ml_pipeline)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> A calm, thoughtful AI companion and end-to-end **Train My AI Studio** built with Kotlin, Jetpack Compose, Room (AES-256-GCM), Firebase AI Logic (`gemini-3.8-flash`), and an autonomous 4-phase local Ollama + Unsloth QLoRA fine-tuning pipeline.

LEO AI is crafted around an earthy, organic aesthetic (pottery terracotta `#C86A51`, botanical sage `#7E947A`, warm ivory `#FDFBF7`, tactile stone surfaces, and editorial serif typography). It pairs a real-time multi-turn AI companion with a full **Train My AI Studio** that ingests raw domain documents into Room, orchestrates local Ollama Teacher & AI-as-a-Judge prompt flows, configures hardware-matched 4-bit Unsloth QLoRA training scripts, and evaluates Base vs. Trained models side by side.

---

## Key Features

### 1. Real-Time LEO Companion (`WelcomeScreen`, `ChatScreen`, `LeoCompanionEngine`)
- **Live Gemini 3.8 Flash Streaming**: Connected directly to `Firebase.ai.generativeModel("gemini-3.8-flash")` with Firebase App Check (`DebugAppCheckProviderFactory` on debug builds, `ReCaptchaEnterpriseProviderFactory` on release builds).
- **Multi-Turn Context & Streaming UI**: Streams assistant tokens in real time while preserving full session context and optimistic message rendering.
- **Live Custom Profile Adaptation**: When a custom profile is toggled active in **Train My AI Studio**, LEO automatically injects your domain system instructions and top-scored Q&A pairs into live chat sessions.
- **Time-of-Day Welcome & Starter Prompts**: Dynamic greetings (*"Good morning."*, *"Good afternoon."*, *"Late night thoughts?"*) and 5 curated starter prompts.

### 2. Train My AI Studio (`TrainAiScreen`, `OllamaDatasetOrchestrator`, `LeoTrainingEngine`)
Accessible directly from the Welcome Screen (`Train My AI` pill) or Settings:
- **Stage 1 · Dataset Ingestion & Generation (Room Document Vault + Local Ollama Prompt Flow)**:
  - **Phase 2A · Raw Document Ingestion Vault (Room)**: Ingest raw text from PDFs, DOCX files, or technical Markdown notes into the Room `ingested_documents` table (`IngestedDocumentEntity`). Every document is encrypted at rest with Android Keystore AES-256-GCM and automatically segmented into overlapping 1,400-character chunks (180-character overlap) via `DocumentIngestionChunker`.
  - **Phase 2B · Local Ollama Prompt Flow Orchestrator**: Select a local Ollama teacher model (`llama3.3`, `qwen2.5:14b`, or `qwen2.5-coder:7b`), configure the local Ollama endpoint (`http://10.0.2.2:11434/api/generate`), inspect the live Teacher & AI-as-a-Judge prompt payload, copy a ready-to-run `curl` command, or execute the end-to-end prompt flow with automatic SHA-256 normalized question hash deduplication and quality score filtering (`>= 8/10`).
  - **One-Tap Dataset Export**: Copy your curated dataset in **Unsloth ChatML `.jsonl`** or **Alpaca `.json`** format.
- **Stage 2 · Hardware-Matched Unsloth 4-bit QLoRA Configurator**:
  - Select your target GPU VRAM or Apple Silicon Unified Memory preset (`NVIDIA 8 GB`, `12–16 GB`, `24 GB+`, `Apple Silicon 16 GB`, `32 GB+`).
  - Automatically selects the optimal 4-bit student model (`Llama-3.2-3B-Instruct`, `Qwen2.5-7B-Instruct`, or `Qwen2.5-14B-Instruct`), calculates safe LoRA rank (`r`), `lora_alpha`, batch size, gradient accumulation steps, and learning rate, and generates copyable `train_qlora_unsloth.py`, `Ollama Modelfile`, and 4-phase CLI orchestrator scripts.
- **Stage 3 · Side-by-Side Base vs. Trained Evaluator**:
  - Run held-out test prompts against both the untuned Base model and your Trained profile side by side, graded objectively (`1–10`) with a written verdict from the AI-as-a-Judge engine.

### 3. Conversations History & Settings (`HistoryScreen`, `SettingsScreen`, `ComplianceDocsDialog`)
- **Chronological Grouping**: Sessions grouped by **TODAY**, **YESTERDAY**, and **EARLIER** with AES-256-GCM encrypted previews.
- **Instant Local Wipe**: One-tap *"Clear all conversations"* erases all sessions and message history from Room.
- **In-App Legal, Security & Compliance Hub**: Interactive 8-tab modal (`PRIVACY`, `TERMS`, `SECURITY`, `GUARDRAILS`, `README`, `LICENSE`, `CODE OF CONDUCT`, `CHANGELOG`).

---

## Autonomous 4-Phase Local ML Pipeline (`ml_pipeline/`)

For desktop/workstation execution, the repository includes a self-contained, zero-dependency Python 3 pipeline in [`ml_pipeline/`](ml_pipeline/) paired with a **1,050+ file structured Markdown knowledge corpus** under [`data/raw_docs/`](data/raw_docs/CORPUS_INDEX.md) (10 engineering domains × 105 guides each, generated via `ml_pipeline/generate_markdown_corpus.py`) that automates local LLM fine-tuning end to end:

| Phase | Module | Responsibility |
| :--- | :--- | :--- |
| **Phase 1** | `ml_pipeline/phase1_hardware_env.py` | Detects NVIDIA CUDA VRAM (`nvidia-smi`), AMD ROCm, or Apple Silicon Unified Memory (`sysctl hw.memsize`), selects a 4-bit student model (`Llama-3.2-3B-Instruct` / `Qwen2.5-7B-Instruct` / `Qwen2.5-14B-Instruct`), and generates an isolated Python venv + PyTorch/Unsloth/TRL bootstrap script. |
| **Phase 2** | `ml_pipeline/phase2_synthetic_dataset.py` | Ingests raw `.pdf`, `.docx`, `.csv`, `.tsv`, `.md`, and `.txt` documents from `--source-dir` (including all 1,050+ Markdown guides in `data/raw_docs/`), chunks text with a 1,600-char sliding window, prompts a local Ollama teacher model (`llama3.3` / `qwen2.5:14b`), and runs an AI-as-a-Judge quality & deduplication pass to export ChatML `.jsonl` and Alpaca `.json`. |
| **Phase 3** | `ml_pipeline/phase3_qlora_trainer.py` | Inspects the cleaned JSONL schema, computes VRAM-safe batch size, gradient accumulation, LoRA rank/alpha, and learning rate, and writes/executes the Unsloth 4-bit QLoRA training script (`SFTTrainer`) + GGUF (`q4_k_m`) & Ollama `Modelfile` export. |
| **Phase 4** | `ml_pipeline/phase4_evaluate_judge.py` | Runs held-out evaluation prompts side by side against the base model and fine-tuned model via local Ollama, then grades instruction adherence, factual accuracy, and formatting consistency (`1–10`) using a local Judge LLM. |

```bash
# Run the full 4-phase pipeline self-test (verifies Phases 1–4 end-to-end)
python3 ml_pipeline/run_pipeline.py --self-test

# Run against your local raw documents folder with local Ollama teacher model
python3 ml_pipeline/run_pipeline.py \
  --source-dir ./data/raw_docs \
  --target-task "Domain documentation, PDFs, and technical Q&A" \
  --teacher-model llama3.3
```

---

## Security & Encryption Architecture

- **Android Keystore AES-256-GCM at Rest (`Aes256GcmCrypto.kt` & `ChatMessageCrypto.kt`)**:
  - Every chat message (`ChatMessageEntity`), session preview (`ChatSessionEntity`), training profile (`TrainingProfileEntity`), synthetic Q&A pair (`TrainingQaPairEntity`), and raw ingested document (`IngestedDocumentEntity`) stored in Room (`leo_ai_room.db`, schema v4) is encrypted using `AES/GCM/NoPadding` with a 256-bit key in `AndroidKeyStore`.
  - Uses a fresh 12-byte (96-bit) `SecureRandom` IV per encryption, a 128-bit authentication tag, `v1:` payload versioning, and Associated Authenticated Data (AAD) bound to `sessionId` or `profileId` to prevent cross-session/cross-profile tampering.
- **Message Sanitization & Character Guardrails (`MessageValidator.kt` & `InputBoundsValidator.kt`)**:
  - Strips ASCII control characters (`\u0000`–`\u001F`), normalizes line endings, and enforces strict character limits (`4,000` chars for messages/answers, `32,000` chars for raw documents, `80` chars for titles) before processing or Room persistence.
- **Zero Hardcoded API Keys**:
  - Uses Firebase AI Logic (`google-services.json` + App Check) with zero client-side `.env` secrets required.

---

## Building & Running

Built with Gradle 9.3.1, Android SDK 36 (`minSdk = 24`), Kotlin, KSP, Room, and Jetpack Compose (Material 3).

```bash
# Run automated JVM unit tests (encryption, chunking, Ollama orchestration, DAO, validator)
gradle :app:testDebugUnitTest

# Assemble debug APK
gradle assembleDebug
```

Output APK is generated at `app/build/outputs/apk/debug/app-debug.apk`.

---

## Legal & Governance Policies

- [MIT License](LICENSE) — Open-source software license.
- [Privacy Policy](PRIVACY.md) — Data storage, AES-256-GCM encryption, retention, and GDPR/CCPA Right to be Forgotten.
- [Terms & Conditions](TERMS.md) — User responsibilities, acceptable use, and AI disclaimers.
- [Security Policy](SECURITY.md) — AES-256-GCM cryptographic architecture and private vulnerability reporting (`creatergame31@gmail.com`).
- [Contributing & Guardrails](CONTRIBUTING.md) — Vibe coding engineering rules and CI pipeline requirements.
- [Code of Conduct](CODE_OF_CONDUCT.md) — Contributor Covenant community standards.
- [Changelog](CHANGELOG.md) — Full semantic release history (`v1.0.0` → `v1.2.0`).
