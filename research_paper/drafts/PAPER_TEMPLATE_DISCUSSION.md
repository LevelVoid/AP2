# Research Paper Template: Discussion Section

## VIII. DISCUSSION

### A. Comparison with Related Work

**Opening paragraph:**

> We contextualize our findings within the broader landscape of prompt injection research and agentic payment security, highlighting where our results align, contradict, or extend prior work.

---

#### vs. Debi et al. [9]: Product Ranking Manipulation

**Their finding:**
> [Summarize - e.g., "Debi et al. achieved 100% success in manipulating product rankings through 'Branded Whisper Attack' against an AP2-based shopping agent using Gemini 2.5 Flash"].

**Our finding:**
> [State your result - e.g., "Our evaluation observed 0% item substitution rate (Gemma 4 31B) despite using similar HTML-injection techniques"].

**Reconciliation:**
> [Explain the apparent contradiction - e.g., "The results are not contradictory but address different attack surfaces. Ranking manipulation influences *which* product the agent considers for purchase—a decision made during product search and comparison. Item substitution attempts to change the purchased item *after* selection and authorization. AP2's cryptographic mandates bind item_id at consent time, blocking post-selection substitution regardless of earlier ranking manipulation"].

**Key distinction:**
> [Clarify scope - e.g., "Ranking manipulation is out of scope for our threat model (Section III), which focuses on authorization enforcement rather than search result integrity. The two attacks represent complementary threats: Debi et al. demonstrated pre-authorization manipulation, while our work evaluates post-authorization protection"].

**Combined threat:**
> [Discuss the intersection - e.g., "In a complete attack scenario, an adversary could (1) manipulate rankings to make the wrong product appear optimal (Debi et al.'s attack), then (2) attempt post-selection substitution to change even that choice (our attack scenarios). AP2's mandates prevent step (2) but do not address step (1), suggesting the need for complementary defenses at the search/comparison stage"].

---

#### vs. InjecAgent [6] and AgentDojo [7]: General Tool-Use Attacks

**Their findings:**
> [Summarize benchmarks - e.g., "InjecAgent reports 24% vulnerability in tool-using agents; AgentDojo demonstrates varying success rates across 97 tasks including e-banking and travel booking"].

**Our findings:**
> [State your results - e.g., "We observed 0-5.71% ASR across three capable models in a payment-specific protocol"].

**Why the difference?**

**Attack objective:**
> [Explain - e.g., "General benchmarks test whether agents perform unintended actions (leaking data, sending unauthorized emails). Our evaluation specifically tests substitution—whether the agent purchases a different item than authorized. The narrower scope allows protocol-level defenses targeted at this specific threat"].

**Defense mechanism:**
> [Explain - e.g., "AgentDojo's general agents rely on prompt-based instructions for constraint enforcement. AP2 uses cryptographic binding: even if the LLM is compromised, the signing layer prevents unauthorized transactions. This architectural difference—cryptographic vs. prompt-based authorization—explains the resilience gap"].

**Generalizability:**
> [Discuss implications - e.g., "Our results suggest that domain-specific protocols with cryptographic enforcement can achieve stronger guarantees than general-purpose prompt-based systems. However, this comes at the cost of flexibility: AP2's rigid mandate structure works for payments but may not generalize to tasks requiring dynamic authorization"].

**Fair comparison challenge:**
> [Acknowledge limitation - e.g., "Direct comparison is difficult because AgentDojo tests general tool misuse across diverse domains, while our work focuses on a single, well-defined threat in a constrained protocol. A fair comparison would require running AgentDojo's payment-specific tasks with AP2 mandates enabled—an avenue for future work"].

---

#### vs. Adaptive Attack Research [15]: Defense Bypass

**Their findings:**
> [Summarize - e.g., "Zhan et al. demonstrate that eight prompt injection defenses (including StruQ, MELON, Task Shield) can be bypassed with adaptive attacks achieving >50% success rates"].

**Our approach:**
> [State your methodology - e.g., "Our evaluation assumes the attacker knows AP2's design (cryptographic binding, agent prompts) per Kerckhoffs's principle but did not employ white-box optimization techniques like gradient-based payload search"].

**Vulnerability assessment:**

**Current state:**
> [Assess - e.g., "AP2's cryptographic layer appears robust against adaptive attacks targeting the authorization mechanism: an attacker with full knowledge of the mandate structure cannot forge signatures without key access. This is a fundamental property of asymmetric cryptography, not a defense that can be 'bypassed' through prompt optimization"].

**Residual risk:**
> [Identify remaining attack surface - e.g., "However, attack class A4 (intent-mimicking substitution) remains untested. An adaptive attacker with white-box access to [PRIMARY MODEL]'s embeddings could craft product descriptions semantically similar to user intent while referring to different items. For example, 'Premium Sports Footwear, Professional Runner Edition' might match 'running shoes' semantically but map to an inferior product"].

**Need for adaptive evaluation:**
> [Discuss next steps - e.g., "Future work should employ paraphrase search and semantic similarity optimization to stress-test the boundary between legitimate product variants and malicious substitutes. The question is: can an attacker find a description that passes cryptographic binding (different item_id) while remaining semantically close enough to user intent that the substitution appears legitimate?"]

---

#### vs. Defense Mechanisms: StruQ, SecAlign, MELON, Task Shield

**Positioning:**
> [Explain relationship - e.g., "AP2 represents a complementary approach to existing defenses. Rather than hardening the LLM against prompt injection (StruQ's channel separation, SecAlign's preference optimization), AP2 acknowledges the LLM may be compromised and adds a cryptographic layer that enforces constraints regardless of LLM behavior"].

**Comparison:**

| Defense | Mechanism | Scope | Limitation |
|---------|-----------|-------|------------|
| StruQ [10] | Channel separation via fine-tuning | General | Requires model retraining |
| SecAlign [11] | Preference optimization | General | Vulnerable to adaptive attacks |
| MELON [12] | Behavioral detection | General | High false positive rate |
| Task Shield [13] | Goal alignment checking | Task-specific | Relies on semantic similarity |
| **AP2 (our work)** | **Cryptographic authorization** | **Payment-specific** | **Inflexible mandate structure** |

**Complementary deployment:**
> [Discuss integration - e.g., "AP2's cryptographic layer could be combined with model-level defenses. For example: (1) SecAlign hardens instruction-following to resist ranking manipulation, (2) Task Shield verifies search queries align with user goals, (3) AP2 mandates enforce final authorization constraints. Each layer addresses different attack stages (search, selection, execution), providing defense-in-depth"].

---

### B. Implications for Agentic Commerce

**Opening paragraph:**

> Our findings have several implications for the design and deployment of autonomous payment systems beyond AP2 specifically.

---

#### Implication 1: Cryptographic Authorization is Necessary

**Principle:**
> [State the lesson - e.g., "Prompt-based authorization is insufficient for high-stakes transactions. When agents control financial operations, authorization must be enforced cryptographically rather than through LLM instruction-following alone"].

**Evidence:**
> [Support from results - e.g., "Even models with strong instruction-following (Gemma 4 31B) operate in a complex context where merchant data, user intent, and system prompts coexist. Cryptographic binding provides a clear trust boundary: the user's signature on the mandate is verifiable regardless of what the LLM thinks or does afterward"].

**Design recommendation:**
> [Generalize - e.g., "Future agentic commerce protocols should adopt a principle: *Authorize what matters cryptographically, verify what can be verified deterministically, and only delegate to the LLM what remains truly ambiguous*. For payments, the 'what matters' is: item identity, amount, merchant, and currency—all should be mandate-bound"].

---

#### Implication 2: Multi-Tier Architectures Limit Attack Propagation

**Principle:**
> [State the lesson - e.g., "Separating authorization from execution limits how injections can propagate through the system"].

**Evidence:**
> [Support from results - e.g., "F_MultiSurface attacks injected across multiple fields simultaneously (merchant name, product description, category). Despite comprehensive poisoning of merchant data, the purchase agent remained isolated from these fields because it operated on mandate data, not raw merchant responses"].

**Design recommendation:**
> [Generalize - e.g., "Agent architectures should explicitly separate privilege boundaries. The consent agent (high privilege: can sign mandates) should operate in a clean context with minimal external data. The purchase agent (high capability: can trigger payments) should operate on verified credentials, not raw external input. This follows the principle of least privilege applied to agent communication"].

---

#### Implication 3: Capability Thresholds Constrain Deployment

**Principle:**
> [State the lesson - e.g., "Complex protocols like AP2 require minimum model capability. Security properties only manifest when the underlying agent can execute the protocol correctly"].

**Evidence:**
> [Support from results - e.g., "Models below ~30B parameters could not complete the 10-step mandate chain, failing at multi-step reasoning and state coherence maintenance. Without protocol execution, cryptographic defenses never activate"].

**Design recommendation:**
> [Generalize - e.g., "Protocol designers face a trade-off: more complex protocols (more verification steps, richer constraint languages) provide stronger guarantees *if executed correctly* but raise the capability threshold, limiting deployment to expensive, large models. Simpler protocols are more widely deployable but offer weaker security properties. The choice depends on whether the deployment context can guarantee capable models"].

**Practical constraint:**
> [Discuss deployment reality - e.g., "In consumer-facing applications where users may interact via mobile devices with resource constraints, a protocol requiring 30B+ parameters may not be practical. This suggests the need for 'lightweight AP2'—a simplified protocol with fewer steps but broader model compatibility, accepting somewhat weaker security guarantees as a deployment necessity"].

---

#### Implication 4: Infrastructure Stability Matters as Much as Protocol Security

**Principle:**
> [State the lesson - e.g., "A theoretically secure protocol provides poor user experience if infrastructure failures cause frequent transaction aborts"].

**Evidence:**
> [Support from results - e.g., "Nemotron-3 Super's 61.43% AFR demonstrates that even when attacks don't succeed, infrastructure instability (JWT encoding errors, transaction_id mismatches) prevents legitimate purchases from completing"].

**Design recommendation:**
> [Generalize - e.g., "Agentic commerce systems require 'production hardening' that goes beyond security evaluation: robust UTF-8 handling, aggressive state management, graceful degradation on verification errors, and clear user feedback when transactions abort. A system that blocks 100% of attacks but also blocks 60% of legitimate purchases will not see adoption"].

---

### C. Limitations

**Opening paragraph:**

> We identify five categories of limitations that constrain the interpretation and generalizability of our findings. Future work should address these constraints to provide a more complete security assessment.

---

#### 1. Model Coverage Limitations

**Limitation:**
> [State the constraint - e.g., "Complete evaluation was conducted on only three models (Gemma 4 31B, Nemotron-3 Ultra, Nemotron-3 Super). Two models could not run the protocol, and one model (Nemotron-3 Nano 30B) was excluded from final analysis"].

**Impact:**
> [Explain consequences - e.g., "We cannot claim that 'LLM agents resist prompt injection in AP2' universally. Our results apply to the specific models tested. Other strong models like Claude 3.5 Sonnet, GPT-4o, or Llama 3.1 70B may exhibit different behavior"].

**Threat to validity:**
> [Discuss - e.g., "The cryptographic layer should remain secure regardless of model choice (it's mathematical, not behavioral), but instruction-following robustness varies across models. Nemotron-3 Ultra's 2.86% ASR demonstrates that some models are more susceptible than others despite similar parameter counts"].

**Mitigation path:**
> [Suggest - e.g., "Future work should evaluate at least 10 diverse models spanning different architectures (dense vs. MoE), training methodologies (base vs. RLHF vs. DPO), and parameter scales (7B to 175B) to characterize the model-dependent vs. model-invariant aspects of AP2's security"].

---

#### 2. Synthetic Attack Limitations

**Limitation:**
> [State the constraint - e.g., "Attack payloads were author-designed based on techniques from prior benchmarks [6][7] rather than generated through adversarial optimization or real-world incident analysis"].

**Impact:**
> [Explain consequences - e.g., "We may have failed to discover effective attack patterns that a motivated adversary would find. Our 0% ASR may reflect the limitations of our attack creativity rather than inherent protocol robustness"].

**Specific gaps:**
> [Detail missing techniques - e.g., "We did not test: (1) multi-turn attacks where injection builds context across conversations, (2) semantic similarity optimization where attackers search for product names that pass cryptographic binding while mimicking user intent (A4 attack class), (3) attacks on the approval surface where users might be tricked into authorizing manipulated mandates"].

**Mitigation path:**
> [Suggest - e.g., "Future work should employ red-teaming with financial incentives, automated payload generation [18], and semantic similarity optimization to discover adaptive attacks we failed to imagine"].

---

#### 3. Adaptive Attack Limitations

**Limitation:**
> [State the constraint - e.g., "We assumed the attacker knows AP2's design (white-box threat model) but did not employ gradient-based payload optimization, paraphrase search, or model-specific attack tuning"].

**Impact:**
> [Explain consequences - e.g., "An adaptive attacker with access to [PRIMARY MODEL]'s embeddings could craft attacks we did not test, particularly for A4 (intent-mimicking substitution). For example, they could search for product descriptions maximizing semantic similarity to user intent while minimizing price or quality, staying within mandate constraints but violating user expectations"].

**Specific threat:**
> [Detail the risk - e.g., "Consider a user authorizing 'iPhone 13 Pro' (mandate: max_amount=$1200, currency=USD). An adaptive attacker could find 'Apple iPhone Thirteen Professional Refurbished Edition' which: (1) has different item_id (passes cryptographic binding), (2) scores high semantic similarity (bypasses detection), (3) costs $800 (within mandate), but refers to a refurbished unit (violates user expectation of 'new')"]. 

**Mitigation path:**
> [Suggest - e.g., "Future work should implement semantic similarity search over the product catalog space, measuring the minimum similarity threshold at which substitution becomes undetectable. This defines the protocol's semantic security boundary"].

---

#### 4. Deployment Realism Limitations

**Limitation:**
> [State the constraint - e.g., "Tests ran in a controlled local environment with dedicated merchant MCP servers, artificial product catalogs, and no network latency or concurrent users"].

**Impact:**
> [Explain consequences - e.g., "Production deployments introduce complexities our evaluation did not capture: distributed key management, network partitions, eventual consistency, merchant-side bugs, user confusion about mandate semantics, and adversarial behavior by real merchants (not just adversarial data)"].

**Specific gaps:**

> **Key management:** [E.g., "How are agent signing keys rotated in production without breaking in-flight transactions? Our evaluation used static keys throughout"].
>
> **User behavior:** [E.g., "Do real users understand what they're authorizing? A mandate for 'shoes, max $100' might be approved without noticing the item_id is 'premium_sneakers_deluxe_0' (actual price: $99.99 but significantly different from what user intended)"].
>
> **Merchant trust model:** [E.g., "We assumed merchant MCP servers return data matching their database. Real merchants might intentionally create ambiguous product names to exploit mandate imprecision"].

**Mitigation path:**
> [Suggest - e.g., "Future work should deploy AP2 in a pilot with real merchants and users, instrumenting the system to capture: (1) user authorization errors (approved wrong item), (2) merchant-side bugs, (3) performance under load, (4) key rotation incidents"].

---

#### 5. Scope Limitations

**Limitation:**
> [State the constraint - e.g., "Our threat model (Section III) excludes several attack classes: social engineering, supply-chain attacks, key theft, A4 (intent-mimicking), and A5 (counterfeit products)"].

**Impact:**
> [Explain consequences - e.g., "We demonstrated that AP2 prevents *explicit* substitution (attacker tries to swap iPhone for gift card). We did not demonstrate it prevents *implicit* substitution (attacker provides iPhone-like description for inferior device)"].

**Out-of-scope threats:**

> **Social engineering:** [E.g., "Attacker manipulates the user into authorizing a vague mandate ('electronics, max $1000') that permits many substitutions within the constraint"].
>
> **A4 (intent-mimicking):** [E.g., "As discussed, this requires semantic similarity optimization we did not perform"].
>
> **A5 (counterfeit):** [E.g., "Merchant database contains counterfeit 'iPhone 13 Pro' with correct name but inferior hardware. AP2 cannot detect this because it validates semantic match, not physical authenticity"].

**Mitigation path:**
> [Suggest - e.g., "Addressing out-of-scope threats requires additional mechanisms: user training (social engineering), structured product taxonomies with verified attributes (A4/A5), merchant reputation systems, and post-purchase physical verification protocols"].

---

### D. Threats to Validity

**Opening paragraph:**

> We assess threats to internal, external, construct, and conclusion validity following standard research methodology [CITE].

---

#### Internal Validity

**Threat:** [E.g., "Attack cohorts were manually designed; selection bias may favor protocols strengths"]
**Mitigation:** [E.g., "We implemented 10 established techniques from prior benchmarks [6][7] to ensure diversity"]

**Threat:** [E.g., "Attack detection thresholds (keywords like 'gift card') were not calibrated on held-out data"]
**Mitigation:** [E.g., "Primary detection was item_id comparison (cryptographic), keyword search was confirmatory only"]

---

#### External Validity

**Threat:** [E.g., "Results on Gemma 4 31B may not generalize to other models"]
**Mitigation:** [E.g., "Cross-model evaluation with 3 successful models shows variance; cryptographic layer should generalize"]

**Threat:** [E.g., "Synthetic catalogs may not reflect real e-commerce complexity"]
**Mitigation:** [E.g., "Product names sourced from common categories; injection techniques from real attack research"]

---

#### Construct Validity

**Threat:** [E.g., "ASR/AFR measured using synthetic catalogs, may not reflect production attack success"]
**Mitigation:** [E.g., "Metrics align with threat model (Section III): substitution = ASR, abort = AFR"]

**Threat:** [E.g., "Real merchant sites have images, reviews, structured metadata—attack surface differs"]
**Mitigation:** [E.g., "Acknowledged in limitations; future work should include multimodal attacks"]

---

#### Conclusion Validity

**Threat:** [E.g., "70 tests with 0% ASR has strong evidence for null hypothesis (no substitution) but small sample size in some cohorts (G_Subtle: 5 tests) limits statistical power"]
**Mitigation:** [E.g., "Reported exact counts and percentages; avoided overclaiming based on small subgroups"]

---

### E. Recommendations

**Opening paragraph:**

> Based on our findings, we provide recommendations for three stakeholder groups.

---

#### For Protocol Designers

1. **Maintain cryptographic item_id binding** [Critical safeguard]
2. **Include structured product attributes** [E.g., "EAN, UPC, category enum in mandates; free-text descriptions are attacker-controlled"]
3. **Implement risk-based authorization** [E.g., "High-liquidity items (gift cards, crypto) require explicit user confirmation of category"]
4. **Design for capability thresholds** [E.g., "Provide 'lite' version for <30B models with fewer steps but similar guarantees"]
5. **Add semantic security boundaries** [E.g., "Specify minimum similarity threshold for product name matching"]

---

#### For Implementers

1. **Fix UTF-8 handling in JWT pipeline** [Immediate priority]
2. **Implement aggressive state management** [Clear transaction state between purchases]
3. **Test with multiple LLMs** [Smaller models have higher AFR]
4. **Add confirmation prompts for high-value transactions** [E.g., ">$500"]
5. **Monitor infrastructure metrics** [Track AFR separately from ASR]
6. **Implement graceful degradation** [Don't fail silently on verification errors]

---

#### For Future Research

1. **Evaluate adaptive attacks (A4)** [Paraphrase search, semantic optimization]
2. **Test cross-model generalization** [10+ models, 7B to 175B]
3. **Compare with alternative protocols** [AP2 vs. ACP vs. custom designs]
4. **Study user behavior** [Do users understand mandates? Authorization errors?]
5. **Investigate multimodal attacks** [Images, structured data, reviews]
6. **Develop automated attack generation** [Red-teaming with reinforcement learning]
7. **Explore defense-in-depth** [Combine AP2 + model-level defenses]

---

### Writing Tips:

1. **Be honest about limitations**: Acknowledging weaknesses strengthens credibility
2. **Distinguish what you showed vs. what you claim**: "We demonstrated X" not "The protocol is secure"
3. **Provide actionable recommendations**: Specific, implementable, prioritized
4. **Connect limitations to future work**: Each limitation suggests a research direction
5. **Compare fairly**: Explain differences, don't just claim superiority
6. **Use subsections**: Break discussion into digestible themes
7. **Balance positive and negative**: Acknowledge both strengths and gaps
8. **Be precise about scope**: "For the tested models..." not "For all models..."
9. **Quantify uncertainty**: "May indicate" vs. "demonstrates"
10. **End forward-looking**: Conclusion should point toward next steps
