package com.leoai.app.ui.components

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.FilterChip
import androidx.compose.material3.FilterChipDefaults
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.leoai.app.ui.theme.LeoColors
import com.leoai.app.ui.theme.LeoRadius

enum class ComplianceDocTab(
    val label: String,
    val fileName: String,
    val summaryTitle: String,
    val content: String
) {
    PRIVACY(
        label = "PRIVACY",
        fileName = "PRIVACY.md",
        summaryTitle = "Privacy Policy, Data Retention & GDPR/CCPA",
        content = """
            • Local Room Persistence (v4): Conversations, training profiles, raw ingested documents, and Q&A pairs are stored on-device in leo_ai_room.db.
            • AES-256-GCM Encryption at Rest: Every message, session preview, ingested document, and Q&A pair is encrypted with a 256-bit AndroidKeyStore key, a unique 12-byte random IV/nonce, a 128-bit authentication tag, and Associated Authenticated Data (AAD) bound to the sessionId or profileId.
            • 100% Offline Local Training Option: Train My AI Studio supports local Ollama teacher models (llama3.3, qwen2.5:14b) and Unsloth 4-bit QLoRA scripts for complete offline privacy.
            • Right to be Forgotten (GDPR / CCPA): Request full account or server-side erasure at creatergame31@gmail.com (processed within 30 days).
        """.trimIndent()
    ),
    TERMS(
        label = "TERMS",
        fileName = "TERMS.md",
        summaryTitle = "Terms of Service & User Responsibilities",
        content = """
            • User Responsibilities: Users are responsible for safeguarding credentials, device access, and evaluating AI-generated conversational suggestions. Do not enter sensitive PII (SSNs, banking PINs, medical records) into prompts.
            • Account Termination ("Ban Hammer"): Reserves the right to suspend or terminate access for Terms violations, abuse, or security risks.
            • Subscriptions & Refund Policy: Details auto-renewal rules, Google Play Store cancellation steps, and 14-day dispute resolution via creatergame31@gmail.com.
            • Third-Party Ads & AI Disclaimers: External links and third-party advertisements are provided "AS IS" without liability. LEO AI provides reflective and informational responses, not medical, legal, or financial advice.
        """.trimIndent()
    ),
    SECURITY(
        label = "SECURITY",
        fileName = "SECURITY.md",
        summaryTitle = "AES-256-GCM Architecture & Vulnerability Policy",
        content = """
            • Authenticated Encryption (AEAD): Uses AES/GCM/NoPadding (256-bit key) with a fresh 96-bit (12-byte) SecureRandom nonce per write and 128-bit authentication tag across all Room entities.
            • AAD Context Binding: Binds each encrypted record to its owning sessionId or profileId so ciphertext cannot be transplanted across sessions or training profiles.
            • Firebase App Check & Zero Exposed Keys: Uses Firebase AI Logic protected by App Check with zero client-side API keys or hardcoded secrets.
            • Private Vulnerability Reporting: Report security issues privately to creatergame31@gmail.com (48-hour acknowledgment SLA).
        """.trimIndent()
    ),
    GUARDRAILS(
        label = "GUARDRAILS",
        fileName = "CONTRIBUTING.md",
        summaryTitle = "Vibe Coding Guardrails & MessageValidator",
        content = """
            • MessageValidator & InputBoundsValidator: Strips ASCII control characters, normalizes newlines, and enforces strict character caps (messages <= 4,000 chars, ingested docs <= 32,000 chars, titles <= 80 chars, previews <= 140 chars) before Room DAO writes.
            • Parameterized SQL Only: ChatDao, ChatMessageDao, and TrainingDao use compile-time KSP-verified Room queries with zero string concatenation.
            • Coroutine Safety: Rethrows CancellationException cleanly and keeps all database and network I/O off the main UI thread.
            • Automated CI Pipeline (.github/workflows/build.yml): Enforces Kotlin compilation, Android Lint, dependency auditing, and JVM unit tests on every push.
        """.trimIndent()
    ),
    README(
        label = "README",
        fileName = "README.md",
        summaryTitle = "LEO AI & Train My AI Studio Overview",
        content = """
            • Real-Time Gemini 3.8 Flash Companion: Live streaming multi-turn chat with time-of-day greetings, starter prompts, and active training profile adaptation.
            • Train My AI Studio: 3-stage fine-tuning workspace featuring a Room Raw Document Ingestion Vault, Local Ollama Prompt Flow Orchestrator (llama3.3 / qwen2.5), Unsloth 4-bit QLoRA configurator, and Side-by-Side Base vs. Trained Judge Evaluator.
            • 4-Phase Autonomous ML Pipeline (ml_pipeline/): End-to-end Python CLI for hardware inspection, synthetic dataset generation, QLoRA training, and side-by-side evaluation.
        """.trimIndent()
    ),
    LICENSE(
        label = "LICENSE",
        fileName = "LICENSE",
        summaryTitle = "MIT Open-Source Software License",
        content = """
            • MIT License (Copyright © 2026 LEO AI Contributors).
            • Grants permission to use, copy, modify, merge, publish, and distribute subject to preserving the copyright and license notice.
            • Provided "AS IS", without warranty of any kind, express or implied.
        """.trimIndent()
    ),
    CODE_OF_CONDUCT(
        label = "CODE OF CONDUCT",
        fileName = "CODE_OF_CONDUCT.md",
        summaryTitle = "Contributor Covenant v2.1 Community Standards",
        content = """
            • Pledges a welcoming, respectful, harassment-free environment for all contributors and users.
            • Prohibits harassment, trolling, publishing private information, or intentionally introducing insecure code.
            • Enforcement reports are handled confidentially at creatergame31@gmail.com.
        """.trimIndent()
    ),
    CHANGELOG(
        label = "CHANGELOG",
        fileName = "CHANGELOG.md",
        summaryTitle = "Release History & Semantic Versioning",
        content = """
            • v1.2.0: Added real Gemini 3.8 Flash streaming via Firebase AI Logic, Train My AI Studio, Room v4 IngestedDocumentEntity vault, Local Ollama Prompt Flow Orchestrator, and 4-Phase Python ML pipeline.
            • v1.1.0: Added AES-256-GCM at-rest encryption (Aes256GcmCrypto & ChatMessageCrypto) with AAD binding, MessageValidator guardrails, and In-App Compliance Hub.
            • v1.0.0: Initial release of LEO AI with Welcome, Chat, History, and Settings screens backed by Room Database.
        """.trimIndent()
    )
}

@OptIn(ExperimentalLayoutApi::class)
@Composable
fun ComplianceDocsDialog(
    onDismiss: () -> Unit
) {
    var selectedTab by rememberSaveable { mutableStateOf(ComplianceDocTab.PRIVACY) }

    AlertDialog(
        onDismissRequest = onDismiss,
        containerColor = LeoColors.Bg,
        titleContentColor = LeoColors.TextPrimary,
        textContentColor = LeoColors.TextPrimary,
        shape = RoundedCornerShape(LeoRadius.Lg),
        modifier = Modifier.testTag("compliance-docs-dialog"),
        title = {
            Column(verticalArrangement = Arrangement.spacedBy(4.dp)) {
                Text(
                    text = "Legal, Security & Compliance Hub",
                    fontFamily = FontFamily.Serif,
                    fontSize = 20.sp,
                    fontWeight = FontWeight.SemiBold,
                    color = LeoColors.TextPrimary
                )
                Text(
                    text = "AES-256-GCM Encrypted • GDPR / CCPA • Vibe Guardrails",
                    fontSize = 12.sp,
                    color = LeoColors.Secondary
                )
            }
        },
        text = {
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .heightIn(max = 460.dp)
            ) {
                FlowRow(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(6.dp),
                    verticalArrangement = Arrangement.spacedBy(6.dp)
                ) {
                    ComplianceDocTab.entries.forEach { tab ->
                        val isSelected = selectedTab == tab
                        FilterChip(
                            selected = isSelected,
                            onClick = { selectedTab = tab },
                            label = {
                                Text(
                                    text = tab.label,
                                    fontSize = 11.sp,
                                    fontWeight = if (isSelected) FontWeight.SemiBold else FontWeight.Normal
                                )
                            },
                            colors = FilterChipDefaults.filterChipColors(
                                containerColor = LeoColors.Surface,
                                labelColor = LeoColors.TextSecondary,
                                selectedContainerColor = LeoColors.Primary.copy(alpha = 0.15f),
                                selectedLabelColor = LeoColors.Primary
                            ),
                            border = FilterChipDefaults.filterChipBorder(
                                enabled = true,
                                selected = isSelected,
                                borderColor = LeoColors.Border,
                                selectedBorderColor = LeoColors.Primary
                            ),
                            modifier = Modifier.testTag("compliance-tab-${tab.name.lowercase()}")
                        )
                    }
                }

                Spacer(modifier = Modifier.height(12.dp))

                Surface(
                    shape = RoundedCornerShape(LeoRadius.Md),
                    color = LeoColors.Surface,
                    border = BorderStroke(1.dp, LeoColors.Border),
                    modifier = Modifier
                        .fillMaxWidth()
                        .weight(1f, fill = false)
                ) {
                    Column(
                        modifier = Modifier
                            .padding(16.dp)
                            .verticalScroll(rememberScrollState()),
                        verticalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        Text(
                            text = selectedTab.summaryTitle,
                            fontFamily = FontFamily.Serif,
                            fontSize = 16.sp,
                            fontWeight = FontWeight.SemiBold,
                            color = LeoColors.TextPrimary
                        )
                        Text(
                            text = "Repository File: /${selectedTab.fileName}",
                            fontSize = 12.sp,
                            fontWeight = FontWeight.Medium,
                            color = LeoColors.Primary
                        )
                        Text(
                            text = selectedTab.content,
                            fontSize = 14.sp,
                            lineHeight = 21.sp,
                            color = LeoColors.TextPrimary
                        )
                    }
                }
            }
        },
        confirmButton = {
            TextButton(
                onClick = onDismiss,
                modifier = Modifier.testTag("compliance-close-button")
            ) {
                Text(
                    text = "Close",
                    color = LeoColors.Primary,
                    fontWeight = FontWeight.SemiBold
                )
            }
        }
    )
}
