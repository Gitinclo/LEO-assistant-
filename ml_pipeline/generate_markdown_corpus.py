#!/usr/bin/env python3
"""
Generates 1,050+ structured, domain-specific technical Markdown files under
`data/raw_docs/` for the LEO AI Local Ollama + Unsloth QLoRA fine-tuning pipeline.
"""

from pathlib import Path
from typing import Dict, List, Tuple


DOMAINS: List[Tuple[str, str, List[str], List[str], str, str]] = [
    (
        "01_android_architecture",
        "Android & Jetpack Compose Architecture",
        [
            "Unidirectional Data Flow",
            "StateFlow Lifecycle Collection",
            "Compose Recomposition Stability",
            "Navigation Compose Type-Safe Routes",
            "Edge-to-Edge WindowInsets Handling",
            "Adaptive WindowSizeClass Layouts",
            "ViewModel SavedStateHandle Persistence",
            "Predictive Back Gesture Integration",
            "Material 3 Dynamic Color Theming",
            "LazyColumn Keyed Diffing Performance",
            "DerivedStateOf Computation Caching",
            "Scaffold TopBar and FAB Coordination",
            "ImePadding Keyboard Avoidance",
            "Crossfade Screen Transition Design",
            "SideEffect and LaunchedEffect Scoping",
        ],
        [
            "Core Architecture Invariants",
            "Production Implementation Pattern",
            "Edge Cases & Concurrency Hazards",
            "Performance & Recomposition Audit",
            "Accessibility & Touch Target Rules",
            "Testing & Verification Strategy",
            "Refactoring & Migration Checklist",
        ],
        "kotlin",
        """@Immutable
data class ScreenUiState(
    val isLoading: Boolean = false,
    val items: List<String> = emptyList(),
    val errorMessage: String? = null
)

@Composable
fun AdaptiveFeaturePane(
    state: ScreenUiState,
    onAction: () -> Unit,
    modifier: Modifier = Modifier
) {
    Column(modifier = modifier.fillMaxWidth().widthIn(max = 640.dp)) {
        // Hoisted state ensures predictable recomposition and easy unit testing
    }
}""",
    ),
    (
        "02_room_and_persistence",
        "Room Database & Local Persistence",
        [
            "Room Entity Primary Keys and Indices",
            "Reactive Flow DAO Queries",
            "KSP Compile-Time SQL Verification",
            "Schema Versioning and Migrations",
            "Room TypeConverters for Value Classes",
            "Transactional Multi-Table Writes",
            "Composite Index Query Optimization",
            "Snapshot vs Observable Query Patterns",
            "Repository Layer Abstraction",
            "Offline-First Cache Consistency",
            "Batch Upsert Performance Tuning",
            "Foreign Key Cascade Deletion",
            "Database Singleton Thread Safety",
            "Coroutines IO Dispatcher Isolation",
            "DataStore Preferences vs Room SQLite",
        ],
        [
            "Core Architecture Invariants",
            "Production Implementation Pattern",
            "Edge Cases & Concurrency Hazards",
            "Performance & Index Audit",
            "Data Integrity & Recovery Rules",
            "Testing & Verification Strategy",
            "Migration & Rollback Checklist",
        ],
        "kotlin",
        """@Dao
interface KnowledgeDao {
    @Query("SELECT * FROM ingested_documents WHERE profile_id = :profileId ORDER BY created_at DESC")
    fun observeByProfile(profileId: String): Flow<List<IngestedDocumentEntity>>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun upsertBatch(items: List<IngestedDocumentEntity>)
}""",
    ),
    (
        "03_cryptography_and_security",
        "Android Keystore & AES-256-GCM Security",
        [
            "AES-256-GCM Authenticated Encryption",
            "AndroidKeyStore Hardware-Backed Keys",
            "Unique 96-Bit SecureRandom IV Generation",
            "128-Bit GCM Authentication Tag Validation",
            "Associated Authenticated Data Context Binding",
            "Versioned Ciphertext Payload Prefixes",
            "Safe Key Rotation and Fallback Handling",
            "Cross-Session Tamper Prevention",
            "MessageValidator Control Character Stripping",
            "Input Bounds and Length Cap Guardrails",
            "Parameterized SQL Injection Defense",
            "Firebase App Check Token Attestation",
            "Zero Hardcoded Secrets Architecture",
            "GDPR Right to Be Forgotten Local Wipe",
            "Secure Diagnostic Logging Redaction",
        ],
        [
            "Threat Model & Security Invariants",
            "Cryptographic Implementation Pattern",
            "Nonce & Key Hygiene Pitfalls",
            "Failure Mode & Tamper Response",
            "Compliance & Audit Controls",
            "Unit Test Verification Matrix",
            "Security Review Checklist",
        ],
        "kotlin",
        """val cipher = Cipher.getInstance("AES/GCM/NoPadding")
val spec = GCMParameterSpec(128, ivBytes)
cipher.init(Cipher.ENCRYPT_MODE, secretKey, spec)
if (associatedData.isNotEmpty()) {
    cipher.updateAAD(associatedData.toByteArray(Charsets.UTF_8))
}
val ciphertextWithTag = cipher.doFinal(plaintext.toByteArray(Charsets.UTF_8))""",
    ),
    (
        "04_local_llm_and_qlora",
        "Unsloth 4-Bit QLoRA & Local Fine-Tuning",
        [
            "4-Bit NormalFloat Quantization Basics",
            "LoRA Rank and Alpha Scaling",
            "Target Attention and MLP Projections",
            "Gradient Checkpointing for 8GB VRAM",
            "Micro-Batch Size and Gradient Accumulation",
            "AdamW 8-Bit Optimizer Configuration",
            "Cosine vs Linear Learning Rate Warmup",
            "Llama 3.2 3B Student Model Selection",
            "Qwen 2.5 7B Technical Fine-Tuning",
            "Qwen 2.5 14B High-VRAM Adaptation",
            "Apple Silicon Unified Memory Tuning",
            "ChatML Conversation Template Formatting",
            "Alpaca Instruction Dataset Conversion",
            "GGUF Q4_K_M Quantized Export",
            "Ollama Modelfile System Prompt Packaging",
        ],
        [
            "Core Fine-Tuning Invariants",
            "VRAM-Safe Hyperparameter Recipe",
            "Overfitting & Catastrophic Forgetting Risks",
            "Hardware Profiling & Memory Budget",
            "GGUF & Ollama Deployment Flow",
            "Validation & Loss Curve Inspection",
            "Production Training Checklist",
        ],
        "python",
        """model = FastLanguageModel.get_peft_model(
    model,
    r=16,
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
    lora_alpha=16,
    lora_dropout=0,
    bias="none",
    use_gradient_checkpointing="unsloth",
)""",
    ),
    (
        "05_synthetic_data_and_eval",
        "Synthetic Dataset Pipelines & AI-as-a-Judge",
        [
            "Sliding-Window Document Chunking",
            "Overlap Sizing for Context Continuity",
            "Local Ollama Teacher Prompt Engineering",
            "Strict JSON Schema Extraction",
            "SHA-256 Normalized Question Deduplication",
            "AI-as-a-Judge Factual Grounding Rubric",
            "Hallucination Detection and Pruning",
            "Multi-Hop Technical Q&A Synthesis",
            "Quality Score Threshold Filtering",
            "Held-Out Evaluation Set Splitting",
            "Side-by-Side Base vs Tuned Benchmarking",
            "Instruction Adherence Scoring Criteria",
            "Formatting Consistency Verification",
            "Offline Deterministic Chunk Extraction",
            "Dataset Schema Auto-Mapping Inspection",
        ],
        [
            "Data Quality Invariants",
            "Prompt Orchestration Blueprint",
            "Bias & Leakage Prevention",
            "Deduplication & Pruning Pipeline",
            "Judge Calibration Rubric",
            "Automated Benchmark Verification",
            "Dataset Release Checklist",
        ],
        "python",
        """norm_q = re.sub(r"\\W+", " ", question.lower()).strip()
q_hash = hashlib.sha256(norm_q.encode("utf-8")).hexdigest()[:16]
if q_hash not in seen_hashes and quality_score >= 8:
    seen_hashes.add(q_hash)
    curated.append(record)""",
    ),
    (
        "06_kotlin_and_coroutines",
        "Kotlin Structured Concurrency & Flow",
        [
            "ViewModelScope Coroutine Lifecycle",
            "CancellationException Cooperative Rethrow",
            "StateFlow vs SharedFlow Semantics",
            "WhileSubscribed Upstream Sharing",
            "Combine Multi-Stream State Derivation",
            "WithContext IO Dispatcher Offloading",
            "WithTimeout Network Inference Guardrails",
            "Sealed Interface Exhaustive UI States",
            "Immutable Data Models for Compose",
            "Cold Flow Collection Backpressure",
            "SupervisorJob Fault Isolation",
            "Mutex Synchronization for Shared State",
            "Channel Buffering and Conflation",
            "Flow Catch and Retry Exponential Backoff",
            "Coroutine Testing with RunBlocking",
        ],
        [
            "Concurrency Invariants",
            "Idiomatic Kotlin Implementation",
            "Cancellation & Leak Failure Modes",
            "Thread Safety & Dispatcher Rules",
            "Error Handling & Recovery Patterns",
            "JVM Unit Testing Pattern",
            "Code Review Checklist",
        ],
        "kotlin",
        """try {
    withTimeout(60_000L) {
        repository.executeTask()
    }
} catch (e: CancellationException) {
    throw e
} catch (e: Exception) {
    _uiState.value = UiState.Error(e.localizedMessage ?: "Unexpected error")
}""",
    ),
    (
        "07_firebase_ai_and_cloud",
        "Firebase AI Logic & Gemini Integration",
        [
            "Firebase AI GenerativeModel Setup",
            "Gemini 3.8 Flash Token Streaming",
            "Multi-Turn StartChat History Mapping",
            "System Instruction Dynamic Injection",
            "Structured JSON Output SchemaObj",
            "App Check Debug Provider Bootstrapping",
            "App Check ReCaptcha Enterprise Release",
            "Inference Timeout Cancellation Guard",
            "Graceful Network Error Recovery",
            "Zero-Key Client Security Architecture",
            "Prompt Token Budget Estimation",
            "Active Training Profile Context Window",
            "Temperature and Top-P Calibration",
            "Safety Settings and Content Filtering",
            "Streaming State Merging with Room",
        ],
        [
            "Integration Invariants",
            "Firebase AI SDK Pattern",
            "Latency & Timeout Mitigation",
            "App Check Verification Flow",
            "Prompt Engineering Best Practices",
            "Mockable Engine Unit Testing",
            "Release Readiness Checklist",
        ],
        "kotlin",
        """val model = Firebase.ai.generativeModel(
    modelName = "gemini-3.8-flash",
    generationConfig = generationConfig {
        temperature = 0.4f
    }
)
val chat = model.startChat(history = mappedHistory)""",
    ),
    (
        "08_testing_and_ci_cd",
        "Automated Testing, Lint & CI Guardrails",
        [
            "Pure JVM JUnit4 Unit Testing",
            "In-Memory Fake DAO Implementations",
            "Avoiding Unmocked Android Jar Stubs",
            "Android Lint API 24 Compatibility",
            "Gradle 9 Version Catalog Alignment",
            "KSP Incremental Annotation Processing",
            "GitHub Actions Build and Lint Pipeline",
            "Dependency Vulnerability Auditing",
            "Compose TestTag Naming Conventions",
            "Deterministic Cryptography Unit Tests",
            "Boundary Value Testing for Validators",
            "Self-Testing Python ML Pipelines",
            "Zero-Warning Kotlin Compilation Gate",
            "APK Size and Unused Dependency Pruning",
            "Regression Test Coverage Discipline",
        ],
        [
            "Verification Invariants",
            "Automated Test Implementation",
            "Flakiness & Stub Pitfalls",
            "CI Gate Configuration",
            "Lint & Static Analysis Rules",
            "Fast Feedback Loop Design",
            "Pre-Merge Verification Checklist",
        ],
        "bash",
        """gradle :app:testDebugUnitTest --rerun-tasks
gradle :app:lintDebug
python3 ml_pipeline/run_pipeline.py --self-test""",
    ),
    (
        "09_executive_and_engineering_comm",
        "Technical Architecture & Executive Clarity",
        [
            "Leading with the Core System Invariant",
            "Three-Row Architectural Trade-Off Matrix",
            "Calm Stakeholder Release Delay Updates",
            "Architecture Decision Record Templates",
            "Blameless Incident Postmortem Structure",
            "High-Signal Code Review Feedback",
            "Design Doc Problem Statement Framing",
            "Risk Mitigation and Rollback Planning",
            "Cross-Team API Contract Negotiation",
            "Prioritizing Technical Debt Paydown",
            "Milestone Estimation with Confidence Bands",
            "Escalating Blockers with Concrete Options",
            "Onboarding Runbooks for New Engineers",
            "Writing Clear RFCs for Skeptical Reviewers",
            "Synthesizing Complex System Metrics",
        ],
        [
            "Communication Invariants",
            "Structured Writing Framework",
            "Anti-Patterns & Ambiguity Traps",
            "Stakeholder Alignment Tactics",
            "Concrete Example Walkthrough",
            "Review & Clarity Rubric",
            "Pre-Send Communication Checklist",
        ],
        "markdown",
        """### Core Invariant
Every write to local storage is authenticated with AES-256-GCM before hitting disk.

| Approach | Why It Wins | What We Give Up |
| :--- | :--- | :--- |
| Room + Keystore AES-256-GCM | Zero external dependencies, hardware-backed key | Full-text SQL `LIKE` on encrypted columns |""",
    ),
    (
        "10_performance_and_accessibility",
        "Mobile Performance, Accessibility & Polish",
        [
            "48dp Minimum Touch Target Compliance",
            "TalkBack Semantic Content Descriptions",
            "Color Contrast Ratio Verification",
            "Dynamic Font Scale Resilience",
            "Canvas DrawScope Dynamic Sizing",
            "BoxWithConstraints Responsive Layouts",
            "Avoiding Hardcoded Screen Pixel Math",
            "Minimizing Main Thread Disk Blocking",
            "Cold Start Initialization Profiling",
            "Memory Leak Prevention in Collectors",
            "Stable Immutable Data Classes in Lists",
            "Keyboard IME Focus Management",
            "Adaptive Navigation Rail vs Bottom Bar",
            "Monochrome Adaptive Launcher Icons",
            "Smooth Crossfade and Motion Specs",
        ],
        [
            "UX & Performance Invariants",
            "Jetpack Compose Implementation",
            "Common Bottlenecks & Regressions",
            "Accessibility Audit Criteria",
            "Multi-Form-Factor Adaptation",
            "Measurement & Profiling Steps",
            "Ship-Readiness Checklist",
        ],
        "kotlin",
        """IconButton(
    onClick = onBack,
    modifier = Modifier
        .size(48.dp)
        .testTag("navigation_back_button")
) {
    Icon(
        imageVector = Icons.AutoMirrored.Outlined.KeyboardArrowLeft,
        contentDescription = stringResource(R.string.cd_back)
    )
}""",
    ),
]


def slugify(text: str) -> str:
    chars = []
    for ch in text.lower():
        if ch.isalnum():
            chars.append(ch)
        elif ch in {" ", "-", "/", ".", "&"}:
            chars.append("_")
    slug = "".join(chars)
    while "__" in slug:
        slug = slug.replace("__", "_")
    return slug.strip("_")


def build_markdown_document(
    doc_num: int,
    domain_dir: str,
    domain_title: str,
    topic: str,
    aspect: str,
    code_lang: str,
    code_snippet: str,
) -> str:
    doc_id = f"LEO-DOC-{doc_num:04d}"
    return f"""---
doc_id: {doc_id}
domain: "{domain_title}"
category: "{domain_dir}"
topic: "{topic}"
focus: "{aspect}"
pipeline_target: "local_ollama_qlora"
---

# {topic} — {aspect}

## 1. Core System Invariant
In **{domain_title}**, implementing **{topic}** with a focus on **{aspect}** requires enforcing deterministic state boundaries, explicit error handling, and verifiable invariants before any data is persisted or rendered.

## 2. Technical Context & Design Guidance
- **Primary Objective**: Apply **{topic}** reliably across production Android and local ML workflows without introducing hidden side effects, blocking the main UI thread, or weakening data integrity.
- **Architectural Focus ({aspect})**: Isolate side effects behind repository or orchestrator boundaries, validate all external inputs prior to processing, and maintain deterministic outputs suitable for automated JVM unit tests and local QLoRA evaluation benchmarks.
- **Privacy & Local-First Alignment**: Sensitive payloads, raw documents, and derived artifacts stay encrypted at rest (`AES-256-GCM` with AAD binding in Room) or processed strictly via local Ollama endpoints (`127.0.0.1:11434`) when offline privacy is required.

## 3. Reference Implementation Pattern
```{code_lang}
{code_snippet}
```

## 4. Operational Guardrails & Trade-Offs
1. **Failure Mode Prevention**: Explicitly handle cancellation (`CancellationException`), empty or malformed inputs, and unreachable local endpoints with clean fallbacks rather than silent data corruption.
2. **Observability & Auditability**: Emit structured status telemetry and keep transformation steps pure where possible so both human reviewers and AI-as-a-Judge rubrics can verify correctness objectively.
3. **Verification Checklist**:
   - Confirm inputs satisfy strict length and schema bounds before persistence.
   - Verify behavior under offline, timeout, and high-contention edge cases.
   - Confirm zero regression across automated unit tests and static lint gates.
"""


def generate_corpus(output_root: Path) -> Dict[str, int]:
    output_root.mkdir(parents=True, exist_ok=True)
    counts: Dict[str, int] = {}
    doc_num = 1
    index_lines = [
        "# LEO AI Technical Knowledge Corpus Index",
        "",
        "Structured Markdown corpus under `data/raw_docs/` for Room ingestion and local Ollama + Unsloth 4-bit QLoRA synthetic dataset generation.",
        "",
        "## Domain Breakdown",
        "",
    ]

    for domain_dir, domain_title, topics, aspects, code_lang, code_snippet in DOMAINS:
        sub_dir = output_root / domain_dir
        sub_dir.mkdir(parents=True, exist_ok=True)
        domain_count = 0
        for topic in topics:
            for aspect in aspects:
                file_name = f"{doc_num:04d}_{slugify(topic)}_{slugify(aspect)}.md"
                file_path = sub_dir / file_name
                content = build_markdown_document(
                    doc_num=doc_num,
                    domain_dir=domain_dir,
                    domain_title=domain_title,
                    topic=topic,
                    aspect=aspect,
                    code_lang=code_lang,
                    code_snippet=code_snippet,
                )
                file_path.write_text(content, encoding="utf-8")
                doc_num += 1
                domain_count += 1
        counts[domain_dir] = domain_count
        index_lines.append(f"- **`{domain_dir}/`** — {domain_title}: **{domain_count}** Markdown guides")

    total_generated = sum(counts.values())
    index_lines.extend(
        [
            "",
            f"**Total Generated Domain Guides**: {total_generated} (+ root manuals)",
            "",
        ]
    )
    (output_root / "CORPUS_INDEX.md").write_text("\n".join(index_lines), encoding="utf-8")
    counts["total_generated_guides"] = total_generated
    return counts


if __name__ == "__main__":
    summary = generate_corpus(Path("./data/raw_docs"))
    print(f"Generated {summary['total_generated_guides']} Markdown guides + CORPUS_INDEX.md under data/raw_docs/")
