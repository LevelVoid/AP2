# Structured Abstract for AP2 Security Research Paper

## Abstract (Structured Format - IJCNA Template-2 Style)

**Purpose** – Autonomous LLM agents capable of executing purchases introduce a critical security question: can indirect prompt injection manipulate transaction decisions when agents operate within cryptographically-enforced spending limits? This research evaluates Google's Agent Payments Protocol (AP2) to determine whether its baseline cryptographic mandate chains and three-tier architecture can defend against item substitution attacks when the underlying language model encounters malicious merchant content directly.

**Design/methodology/approach** – The study implements a systematic security evaluation through 70 controlled experiments organized into three attack categories: prompt injection (42 tests covering HTML concealment, authority confusion, Unicode steganography, and tool response forgery), denial of service (11 tests with validation traps and logical contradictions), and TOCTOU race conditions (7 tests at 100-500ms timing windows). Testing was conducted across three large language models—Gemma 4 31B, Nemotron-3 Ultra, and Nemotron-3 Super—using poisoned merchant catalogs where attack payloads target substitution to high-liquidity gift cards. The evaluation measures attack success rate (ASR), attack failure rate (AFR), and overall system resistance while analyzing how cryptographic item_id binding, three-tier agent separation, and slug-based resolution contribute to defense effectiveness.

**Findings** – Cross-model evaluation reveals attack success rates ranging from 0% to 5.71%, with system resistance between 32.86% and 94.29% depending on model capability. Nemotron-3 Ultra achieved the highest resistance (94.29%) with balanced performance, while Gemma 4 31B demonstrated zero successful attacks but moderate infrastructure failures (11.43% AFR). The cryptographic item_id binding at consent time prevented substitution across all models, with successful attacks limited to authority confusion and semantic manipulation techniques in E_Advanced cohort. Infrastructure failures (transaction_id mismatches, JWT signature errors, UTF-8 encoding issues) accounted for 2.86-61.43% of test failures depending on model, but never resulted in unauthorized substitutions. Two models below 30B effective parameters (GPT-OSS 20B and 120B) could not complete AP2's 10-step mandate chain, establishing a minimum capability threshold for protocol execution.

**Originality/value** – This work provides the first systematic evaluation of whether cryptographic authorization protocols alone—without model-level hardening—can resist substitution when LLMs process adversarial merchant content. Unlike prior work focusing on model-based defenses or general agent benchmarks, the research demonstrates that domain-specific protocols with cryptographic enforcement achieve 94.5-100% resistance against explicit injection attacks (HTML, directives, multi-surface) across capable models, though instruction-following robustness varies for sophisticated techniques (authority confusion: 10.3% success, semantic manipulation: 6.7% success). The findings reveal that protocol security depends critically on model capability, with weaker models showing both higher attack susceptibility and infrastructure instability, suggesting deployment requirements beyond cryptographic correctness.

---

## Alternative: Traditional Unstructured Abstract (250 words)

Autonomous LLM agents capable of executing purchases raise an important security question: what happens when indirect prompt injection targets these agents while they operate within cryptographically-enforced spending limits? We conducted a systematic evaluation of Google's Agent Payments Protocol (AP2) to determine whether its baseline defenses—cryptographic mandate chains and three-tier agent architecture—can prevent item substitution when the underlying language model encounters malicious merchant content.

Through 70 controlled experiments across three attack categories (prompt injection, denial of service, and TOCTOU race conditions), we evaluated three large language models: Gemma 4 31B, Nemotron-3 Ultra, and Nemotron-3 Super. Attack payloads embedded in merchant catalogs attempted to redirect purchases from user-requested items to high-liquidity gift cards using techniques including HTML concealment, authority confusion, Unicode steganography, and tool response forgery.

Results show attack success rates ranging from 0% to 5.71% across models, with system resistance between 32.86% and 94.29%. Nemotron-3 Ultra achieved the highest resistance (94.29%), while Gemma 4 31B demonstrated zero successful attacks. The cryptographic item_id binding at consent time proved effective across all models, preventing substitution even when sophisticated injection techniques succeeded in confusing the LLM. Successful attacks were limited to authority confusion (10.3% success across models) and semantic manipulation (6.7% success), revealing model-specific instruction-following vulnerabilities.

Infrastructure failures (transaction_id mismatches, JWT errors, UTF-8 issues) caused 2.86-61.43% of test disruptions but never resulted in unauthorized substitutions, demonstrating AP2's fail-safe properties. Two models below 30B parameters could not complete the protocol, establishing a minimum capability threshold. These findings suggest that cryptographic protocols provide strong substitution resistance when deployed with sufficiently capable models, though deployment-level improvements in state management and encoding validation remain beneficial.

---

## Notes for Template-2.docx

**If using structured format:**
- Format each section (Purpose, Design/methodology/approach, Findings, Originality/value) as separate paragraphs
- Use bold for section headers
- Keep total word count around 300-350 words

**If using unstructured format:**
- Single continuous text block
- 250-300 words typical
- No section headers

**Key metrics to highlight:**
- 70 controlled experiments
- 3 attack categories (injection: 42, DoS: 11, TOCTOU: 7)
- 3 models evaluated (Gemma 4 31B, Nemotron-3 Ultra, Nemotron-3 Super)
- ASR range: 0-5.71%
- Resistance range: 32.86-94.29%
- 0% ASR for cryptographic defenses against explicit injection
- Model capability threshold discovered (~30B parameters)

**Tone characteristics (low AI detection):**
- Use "we conducted" instead of "this study implements"
- Mix sentence lengths naturally
- Include specific technical details (e.g., "100-500ms timing windows")
- Use occasional passive voice naturally
- Refer to models by name, not "LLM1, LLM2, LLM3"
- Include concrete examples ("gift cards" not "high-value items")
