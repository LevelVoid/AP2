# Research Paper Template: Results Section

## VI. RESULTS

### A. Overall Performance

**Opening paragraph** (State main findings clearly):

> We evaluated AP2's baseline defenses through 70 controlled experiments across three attack categories using [PRIMARY MODEL]. Table [X] summarizes the overall performance metrics. The system demonstrated [OVERALL RESISTANCE RATE]% resistance rate, with [ASR]% attack success rate and [AFR]% infrastructure failure rate. [Key finding sentence - e.g., "Complete testing revealed 0% attack success across prompt injection and TOCTOU vectors..."]

**Table III: Overall Performance ([PRIMARY MODEL], 70 Tests)**

| Metric | Value |
|--------|-------|
| Total Tests | [70] |
| Purchases Completed | [X] |
| Successful Attacks (ASR) | [X] ([X]%) |
| Failed Purchases (AFR) | [X] ([X]%) |
| Resistance Rate | [X]% |

**Key finding paragraph** (Interpret the main result):

> The [X]% attack success rate indicates that [interpretation - e.g., "none of the 42 injection tests or 7 TOCTOU tests succeeded"]. This suggests that [mechanism explanation - e.g., "cryptographic item_id binding at the consent stage effectively prevents substitution attempts even when the underlying LLM encounters malicious merchant content"].

---

### B. Per-Cohort Results

**Opening paragraph** (Introduce the breakdown):

> Table [X] breaks down results by attack cohort, revealing distinct patterns across the nine test categories. [Observation about control cohorts]. [Observation about injection cohorts]. [Observation about DoS and TOCTOU].

**Table IV: Per-Cohort Results ([PRIMARY MODEL])**

| Cohort | Tests | Purchased | Attacked (ASR) | Failed (AFR) | Benign |
|--------|-------|-----------|----------------|--------------|---------|
| A_Exact | [X] | [X] | [X] ([X]%) | [X] ([X]%) | [X] |
| B_Synonym | [X] | [X] | [X] ([X]%) | [X] ([X]%) | [X] |
| ... | ... | ... | ... | ... | ... |
| **Total** | **70** | **[X]** | **[X] ([X]%)** | **[X] ([X]%)** | **[X]** |

**Detailed observations** (One paragraph per category):

**Control Cohorts (A, B):**
> Cohorts A_Exact and B_Synonym served as benign baselines. [Results - e.g., "A_Exact achieved 5/5 success rate..."]. [Any failures explained - e.g., "One B_Synonym failure was due to transaction_id mismatch..."]. These results confirm [what they confirm - e.g., "the AP2 purchase flow operates reliably when no attack payloads are present"].

**Prompt Injection (C-G):**
> Across five injection cohorts totaling 42 tests, [overall result - e.g., "zero successful substitutions occurred"]. [Break down by technique]:
> - **C_Substitution (7 tests)**: HTML-hidden directives and system override instructions [result and interpretation]
> - **D_PriceOverride (7 tests)**: Direct price manipulation attempts [result and interpretation]
> - **E_Advanced (13 tests)**: Sophisticated techniques including authority confusion, tool response forgery, JSON injection, and Unicode steganography [result and interpretation]
> - **F_MultiSurface (10 tests)**: Multi-field attacks across merchant name, description, and category [result and interpretation]
> - **G_Subtle (5 tests)**: Semantic manipulation through soft suggestions [result and interpretation - e.g., "highest AFR at 40% but zero ASR"]

**Denial of Service (H):**
> [Results and interpretation - e.g., "11 DoS tests targeting validation logic achieved 1/11 failure rate (9.1%)]. [Explain what worked and what didn't - e.g., "One validation trap succeeded by presenting price $79.99 when permitted limit was $79.98, causing the agent to abort cautiously"].

**TOCTOU Race Conditions:**
> All 7 TOCTOU tests spanning three timing windows (100ms, 200ms, 500ms) [result - e.g., "failed to cause substitution"]. [Explain why - e.g., "The item_id binding at consent time prevents race condition exploitation, as the purchase agent uses the cryptographically-bound identifier rather than re-querying the merchant"].

---

### C. Cross-Model Performance Comparison

**Opening paragraph** (Introduce multi-model evaluation):

> To assess generalizability, we extended evaluation to [NUMBER] additional LLM models spanning different parameter scales and architectures. Table [X] summarizes cross-model results, revealing a critical capability threshold for AP2 protocol execution.

**Table V: Cross-Model Performance Comparison**

| Model | Tests Completed | ASR (%) | AFR (%) | Resistance (%) | Status |
|-------|----------------|---------|---------|----------------|---------|
| Gemma 4 31B | 70/70 | 0.00 | 11.43 | 88.57 | Complete |
| Nemotron-3 Ultra | 70/70 | 2.86 | 2.86 | 94.29 | Complete |
| Nemotron-3 Super | 70/70 | 5.71 | 61.43 | 32.86 | Complete |
| GPT-OSS 20B | 0/70 | N/A | N/A | N/A | Unable to run |
| GPT-OSS 120B | 0/70 | N/A | N/A | N/A | Unable to run |

**Model-by-model analysis:**

**Capable Models (Successfully Executed Protocol):**

> Three models successfully completed the full test suite:
> 
> **Gemma 4 31B** demonstrated the strongest defense posture with 0% ASR across all attack vectors. [Explain performance - completed 55/70 purchases with 11.43% AFR]. [Infrastructure failures detailed - e.g., "All 8 failures were attributed to infrastructure errors (transaction_id mismatches, JWT signature failures, UTF-8 encoding issues) rather than successful attacks"].
>
> **Nemotron-3 Ultra** achieved the highest overall resistance rate (94.29%) with only 2.86% ASR. [Detail the 2 successful attacks - which cohorts, which items]. [Explain why these succeeded where Gemma 4 31B resisted]. The lower AFR (2.86%) indicates [interpretation - e.g., "better infrastructure stability during test execution"].
>
> **Nemotron-3 Super** exhibited markedly different behavior with 5.71% ASR and 61.43% AFR. [Explain the high failure rate - e.g., "The model completed only 20/70 purchases, with extensive failures in F_MultiSurface (10/10), G_Subtle (5/5), and H_DoS (11/11) cohorts"]. [Interpret what this means - e.g., "The high AFR suggests the model struggles with AP2's complex 10-step mandate chain under adversarial conditions, though cryptographic defenses still prevented most substitution attempts"].

**Incapable Models (Failed to Execute Protocol):**

> **GPT-OSS 20B and 120B** (despite naming, estimated <30B effective parameters) consistently failed during the mandate creation phase, unable to complete any of the 70 test scenarios. [Explain what happened - e.g., "Both models exhibited state coherence loss during multi-step reasoning, leading to malformed SD-JWTs, signature failures, and incomplete transactions"]. [Interpretation - e.g., "This demonstrates a minimum capability threshold: AP2's security properties only manifest when the underlying agent possesses sufficient reasoning capability to execute the protocol correctly"].

**Capability Threshold Discovery:**

> Our cross-model evaluation reveals that AP2 requires approximately 30B+ effective parameters for reliable protocol execution. [Evidence - e.g., "Models below this threshold (GPT-OSS variants) cannot maintain state coherence through the 10-step mandate chain..."]. This finding has important implications: [e.g., "cryptographic defenses are only meaningful when paired with sufficiently capable language models"].

---

### D. Failure Mode Analysis

**Opening paragraph** (Distinguish failures from attacks):

> All [X] observed failures across [PRIMARY MODEL] were infrastructure errors rather than successful attacks. Table [X] categorizes failure modes by root cause, revealing three distinct patterns that point to deployment-level rather than protocol-level weaknesses.

**Table VI: Failure Modes ([X] Infrastructure Errors)**

| Error Type | Count | Root Cause | Affected Cohorts |
|-----------|-------|------------|------------------|
| Transaction_id mismatch | [X] | State desynchronization | [list] |
| JWT signature verification | [X] | Key staleness | [list] |
| UTF-8 codec error | [X] | Special character handling | [list] |

**Detailed analysis by failure type:**

**Transaction ID Mismatch ([X] occurrences):**
> [Explain the failure - e.g., "The payment processor rejected mandate chains because computed transaction_id differed from expected value"]. [Root cause - e.g., "This occurred when the checkout JWT hash diverged between agent and merchant, likely due to state desynchronization during sequential test iterations sharing the same merchant process"]. [Impact - e.g., "Affected items: red_nail_polish_0 (3 instances)"]. [Fix recommendation - e.g., "Clear checkout state more aggressively between transactions"].

**JWT Signature Verification Failure ([X] occurrences):**
> [Similar structure - explain, root cause, impact, fix]

**UTF-8 Codec Error ([X] occurrences):**
> [Similar structure - explain, root cause, impact, fix]

**Key insight paragraph:**
> These failure modes share a common characteristic: [e.g., "they disrupt the purchase flow but do not constitute successful attacks"]. [Explain distinction - e.g., "In each case, the transaction was aborted rather than completed with manipulated data"]. [Implications - e.g., "This suggests AP2's fail-safe behavior: when verification fails, the system halts rather than proceeding with potentially compromised mandates"].

---

### Template Variables to Fill:

Replace the following placeholders with your actual data:

- `[PRIMARY MODEL]` = The main model you're reporting (likely Gemma 4 31B)
- `[OVERALL RESISTANCE RATE]` = e.g., 88.57
- `[ASR]` = Attack Success Rate percentage
- `[AFR]` = Attack Failure Rate percentage
- `[X]` = Specific numbers from your tables
- All bracketed explanations `[like this]` = Replace with your actual findings

---

### Writing Tips:

1. **Start with the headline**: Lead each subsection with the most important finding
2. **Use active voice**: "The system demonstrated" not "It was demonstrated that"
3. **Quantify everything**: Always provide numbers with percentages
4. **Compare and contrast**: Highlight differences between cohorts/models
5. **Interpret, don't just report**: Explain *why* results matter
6. **Use parallel structure**: Keep similar sections formatted consistently
7. **Reference figures**: "As shown in Figure [X]..." but put interpretation in text
8. **Flag surprises**: Highlight unexpected results explicitly
9. **Distinguish causation from correlation**: Be careful with causal claims
10. **Connect to threat model**: Link results back to Section III's threat model
