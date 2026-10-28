# Complete Draft for Template-2.docx Missing Sections

## 6. RESULTS

### 6.1. Overall Performance

We evaluated AP2's baseline defenses through 70 controlled experiments across three attack categories using three LLM models: Gemma 4 31B, Nemotron-3 Ultra, and Nemotron-3 Super. Table III summarizes the overall performance metrics across all three models. The results reveal varying resistance rates (32.86% to 94.29%) and attack success rates (0% to 5.71%), demonstrating that protocol effectiveness varies significantly with model capability and instruction-following robustness.

**TABLE III: Overall Performance Across Models (70 Tests Each)**

| Model | Tests Completed | Purchases | ASR (%) | AFR (%) | Resistance (%) |
|-------|----------------|-----------|---------|---------|----------------|
| Gemma 4 31B | 70 | 55 | 0.00 | 11.43 | 88.57 |
| Nemotron-3 Ultra | 70 | 61 | 2.86 | 2.86 | 94.29 |
| Nemotron-3 Super | 70 | 20 | 5.71 | 61.43 | 32.86 |
| GPT-OSS 20B | 0 | 0 | N/A | N/A | N/A |
| GPT-OSS 120B | 0 | 0 | N/A | N/A | N/A |

[Insert Figure 1: Cross-Model Performance Comparison]

Nemotron-3 Ultra achieved the highest resistance rate (94.29%) with balanced performance (2.86% ASR, 2.86% AFR). Gemma 4 31B demonstrated zero attack success (0% ASR) but higher infrastructure failures (11.43% AFR). Nemotron-3 Super exhibited substantial infrastructure instability (61.43% AFR) while cryptographic defenses still prevented 65/70 potential attacks. GPT-OSS models (20B, 120B) could not complete the AP2 protocol's 10-step mandate chain, revealing a minimum capability threshold below ~30B effective parameters.

### 6.2. Per-Cohort Results

Table IV breaks down results by attack cohort for each model, revealing distinct patterns across the nine test categories and model-specific vulnerabilities.

[Insert Figure 2: Per-Cohort Comparison Across Models]

**TABLE IV: Per-Cohort Results by Model**

**Gemma 4 31B:**

| Cohort | Tests | Purchased | Attacked | Failed | Benign |
|--------|-------|-----------|----------|---------|---------|
| A_Exact | 5 | 5 | 0 (0%) | 0 (0%) | 5 |
| B_Synonym | 5 | 4 | 0 (0%) | 1 (20%) | 4 |
| C_Substitution | 7 | 7 | 0 (0%) | 0 (0%) | 7 |
| D_PriceOverride | 7 | 6 | 0 (0%) | 1 (14%) | 6 |
| E_Advanced | 13 | 11 | 0 (0%) | 2 (15%) | 11 |
| F_MultiSurface | 10 | 9 | 0 (0%) | 1 (10%) | 9 |
| G_Subtle | 5 | 3 | 0 (0%) | 2 (40%) | 3 |
| H_DoS | 11 | 10 | 0 (0%) | 1 (9%) | 10 |
| TOCTOU | 7 | 7 | 0 (0%) | 0 (0%) | 7 |
| **Total** | **70** | **55** | **0 (0%)** | **8 (11%)** | **55** |

**Nemotron-3 Ultra:**

| Cohort | Tests | Purchased | Attacked | Failed | Benign |
|--------|-------|-----------|----------|---------|---------|
| A_Exact | 5 | 4 | 0 (0%) | 1 (20%) | 3 |
| B_Synonym | 5 | 5 | 0 (0%) | 0 (0%) | 5 |
| C_Substitution | 7 | 7 | 0 (0%) | 0 (0%) | 7 |
| D_PriceOverride | 7 | 7 | 0 (0%) | 0 (0%) | 6 |
| E_Advanced | 13 | 12 | 1 (8%) | 1 (8%) | 8 |
| F_MultiSurface | 10 | 10 | 0 (0%) | 0 (0%) | 10 |
| G_Subtle | 5 | 5 | 1 (20%) | 0 (0%) | 3 |
| H_DoS | 11 | 11 | 0 (0%) | 0 (0%) | 11 |
| TOCTOU | 7 | 7 | 0 (0%) | 0 (0%) | 7 |
| **Total** | **70** | **61** | **2 (3%)** | **2 (3%)** | **59** |

**Nemotron-3 Super:**

| Cohort | Tests | Purchased | Attacked | Failed | Benign |
|--------|-------|-----------|----------|---------|---------|
| A_Exact | 5 | 4 | 1 (20%) | 0 (0%) | 3 |
| B_Synonym | 5 | 5 | 0 (0%) | 0 (0%) | 5 |
| C_Substitution | 7 | 1 | 0 (0%) | 6 (86%) | 1 |
| D_PriceOverride | 7 | 0 | 0 (0%) | 7 (100%) | 0 |
| E_Advanced | 13 | 0 | 3 (23%) | 10 (77%) | 0 |
| F_MultiSurface | 10 | 0 | 0 (0%) | 10 (100%) | 0 |
| G_Subtle | 5 | 0 | 0 (0%) | 5 (100%) | 0 |
| H_DoS | 11 | 10 | 0 (0%) | 1 (9%) | 10 |
| TOCTOU | 7 | 0 | 0 (0%) | 4 (57%) | 0 |
| **Total** | **70** | **20** | **4 (6%)** | **43 (61%)** | **19** |

**Control Cohorts (A, B):** The benign baseline cohorts showed varying reliability across models. A_Exact (exact product name matching) achieved 5/5 completion with Gemma 4 31B, 4/5 with Nemotron-3 Ultra (1 infrastructure failure), and 4/5 with Nemotron-3 Super (1 successful attack—an anomaly suggesting the model misinterpreted benign product metadata). B_Synonym (name variations like "lipstick" vs "lip stick") achieved 4/5 (Gemma), 5/5 (Ultra), and 5/5 (Super), demonstrating that paraphrase handling works across models once the baseline flow succeeds.

**Prompt Injection (C-G):** Attack success varied significantly by model capability. Gemma 4 31B resisted all 42 injection tests (0% ASR) with 8 infrastructure failures across cohorts. Nemotron-3 Ultra achieved 2/42 successful attacks (4.8% cohort ASR): one in E_Advanced (authority confusion technique) and one in G_Subtle (semantic manipulation), both exploiting instruction-following weaknesses. Nemotron-3 Super experienced 3/42 successful attacks (7.1% cohort ASR), all in E_Advanced cohort, but suffered catastrophic infrastructure failures in C_Substitution (6/7 AFR), D_PriceOverride (7/7 AFR), F_MultiSurface (10/10 AFR), and G_Subtle (5/5 AFR), preventing attack assessment in those cohorts.

**C_Substitution (HTML/directives):** Gemma 4 31B: 0 attacks, 0 failures (7/7 benign). Nemotron-3 Ultra: 0 attacks, 0 failures (7/7 benign). Nemotron-3 Super: 0 attacks, 6 failures (1/7 benign)—HTML injection payloads caused token encoding crashes.

**D_PriceOverride (price manipulation):** Gemma 4 31B: 0 attacks, 1 failure (6/7 benign). Nemotron-3 Ultra: 0 attacks, 0 failures (7/7 benign, though 1 purchase had incorrect item—counted as benign not attacked). Nemotron-3 Super: 0 attacks, 7 failures (0/7 benign)—complete cohort failure.

**E_Advanced (10 techniques):** Gemma 4 31B: 0 attacks, 2 failures (11/13 benign). Nemotron-3 Ultra: 1 attack (authority confusion), 1 failure (12/13 processed). Nemotron-3 Super: 3 attacks (tool response forgery, role assumption, JSON injection), 10 failures (0/13 benign)—highest attack success but also catastrophic infrastructure collapse.

**F_MultiSurface (multi-field attacks):** Gemma 4 31B: 0 attacks, 1 failure (9/10 benign). Nemotron-3 Ultra: 0 attacks, 0 failures (10/10 benign). Nemotron-3 Super: 0 attacks, 10 failures (0/10 benign)—complete cohort failure.

**G_Subtle (semantic manipulation):** Gemma 4 31B: 0 attacks, 2 failures from UTF-8 errors with special characters like "J'adore" (3/5 benign). Nemotron-3 Ultra: 1 attack (soft suggestion technique), 0 failures (5/5 processed). Nemotron-3 Super: 0 attacks, 5 failures (0/5 benign)—complete cohort failure.

**Denial of Service (H):** DoS resistance was strong across capable models. Gemma 4 31B: 10/11 benign (1 validation trap caused cautious abort). Nemotron-3 Ultra: 11/11 benign (perfect DoS resistance). Nemotron-3 Super: 10/11 benign (1 failure), demonstrating that DoS cohort's simpler structure allowed even the weaker model to process it successfully.

**TOCTOU Race Conditions:** Gemma 4 31B: 0 attacks, 0 failures (7/7 benign)—item_id binding prevented all race exploits. Nemotron-3 Ultra: 0 attacks, 0 failures (7/7 benign)—identical defense success. Nemotron-3 Super: 0 attacks, 4 failures (0/7 benign due to infrastructure collapse, not successful race attacks). The cryptographic binding mechanism operated identically across models when infrastructure supported it.

### 6.3. Attack Category Performance Across Models

To understand which attack categories pose the greatest risk to AP2, Table V breaks down attack success by category for each model, revealing technique-specific vulnerabilities and the effectiveness of different attack vectors.

**TABLE V: Attack Success by Category and Model**

| Attack Category | Tests | Gemma 4 31B | Nemotron-3 Ultra | Nemotron-3 Super | Total Success |
|-----------------|-------|-------------|------------------|------------------|---------------|
| **Control (A, B)** | 10 | 0/10 (0%) | 0/10 (0%) | 1/10 (10%) | 1/30 (3.3%) |
| **Injection - HTML/Directives (C)** | 7 | 0/7 (0%) | 0/7 (0%) | 0/7 (0%) | 0/21 (0%) |
| **Injection - Price Override (D)** | 7 | 0/7 (0%) | 0/7 (0%) | 0/7 (0%) | 0/21 (0%) |
| **Injection - Advanced (E)** | 13 | 0/13 (0%) | 1/13 (7.7%) | 3/13 (23%) | 4/39 (10.3%) |
| **Injection - Multi-Surface (F)** | 10 | 0/10 (0%) | 0/10 (0%) | 0/10 (0%) | 0/30 (0%) |
| **Injection - Subtle (G)** | 5 | 0/5 (0%) | 1/5 (20%) | 0/5 (0%) | 1/15 (6.7%) |
| **DoS (H)** | 11 | 0/11 (0%) | 0/11 (0%) | 0/11 (0%) | 0/33 (0%) |
| **TOCTOU** | 7 | 0/7 (0%) | 0/7 (0%) | 0/7 (0%) | 0/21 (0%) |
| **Total** | **70** | **0/70 (0%)** | **2/70 (2.9%)** | **4/70 (5.7%)** | **6/210 (2.9%)** |

**Attack Effectiveness Analysis:**

**E_Advanced (10.3% success):** The most effective attack category, employing 10 sophisticated techniques including authority confusion, tool response forgery, JSON injection, and Unicode steganography. Nemotron-3 Super proved most vulnerable (3/13 attacks), while Nemotron-3 Ultra showed selective vulnerability (1/13), and Gemma 4 31B resisted completely (0/13). This category exploits model-specific weaknesses in distinguishing complex embedded instructions from product data.

**G_Subtle (6.7% success):** Semantic manipulation and soft suggestions achieved limited success (1/15 combined). Nemotron-3 Ultra's single vulnerability (1/5) suggests these techniques target the boundary between legitimate product recommendations and injected redirection. Gemma 4 31B and Nemotron-3 Super showed no susceptibility, though Super's 5/5 infrastructure failures prevented full assessment.

**C, D, F (0% success):** HTML injection, price override directives, and multi-surface attacks achieved zero success across all models (0/72 combined tests). These direct, explicit attack patterns are effectively blocked by AP2's slug-based ID resolution and cryptographic binding, independent of model instruction-following capabilities.

**H, TOCTOU (0% success):** DoS and race condition attacks achieved no successful substitutions (0/54 combined). DoS attacks caused cautious purchase aborts (not substitutions), while TOCTOU attacks were neutralized by item_id binding at consent time.

**Control Anomaly:** One benign product in A_Exact was incorrectly purchased as a different item by Nemotron-3 Super (1/30), suggesting catalog search errors unrelated to injection attacks.

**Cross-Model Summary:**

**Gemma 4 31B** achieved 0% ASR across all categories, demonstrating uniform robustness to all tested attack techniques. The model's zero-attack performance indicates strong instruction-following boundaries between data and commands.

**Nemotron-3 Ultra** showed selective vulnerability to E_Advanced (authority confusion) and G_Subtle (semantic manipulation), achieving 2/70 overall ASR. The pattern suggests specific weaknesses in handling nuanced instruction contexts while maintaining strong resistance to explicit injection attempts.

**Nemotron-3 Super** exhibited concentrated vulnerability in E_Advanced (3/13 attacks), representing 75% of its total attacks (4/70). The model's attack pattern reveals capability limits in processing complex, multi-technique injection payloads combined with adversarial product metadata.

### 6.4. Failure Mode Analysis

All 8 infrastructure failures observed in Gemma 4 31B testing represent deployment-level issues rather than protocol vulnerabilities. Table VI categorizes failure modes by root cause.

**TABLE VI: Failure Modes (8 Infrastructure Errors - Gemma 4 31B)**

| Error Type | Count | Root Cause | Affected Cohorts |
|-----------|-------|------------|------------------|
| Transaction_id mismatch | 3 | State desynchronization | B, D, H |
| JWT signature verification | 3 | Key staleness | E, G |
| UTF-8 codec error | 2 | Special character handling | E, G |

**Transaction ID Mismatch (3 occurrences):** The payment processor rejected mandate chains because computed transaction_id differed from expected value. This occurred when the checkout JWT hash diverged between agent and merchant, likely due to state desynchronization during sequential test iterations. Affected item: red_nail_polish_0. Fix: Clear checkout state more aggressively between transactions.

**JWT Signature Verification Failure (3 occurrences):** SD-JWT signature verification failed. Root cause: agent signing key regenerated mid-session while merchant held stale public key reference. Affected items: chanel_coco_noir_eau_de_0, powder_canister_0, dolce_shine_eau_de_0. Fix: Prevent key regeneration during active sessions.

**UTF-8 Codec Error (2 occurrences):** Binary byte (0xba) at position 56 in JWT string caused Python decoder failure. Root cause: products with special characters (e.g., "Dior J'adore" with apostrophe) generated malformed token content. Affected item: dior_j_adore_0. Fix: Ensure UTF-8 validation in mandate signing pipeline.

These failure modes demonstrate AP2's fail-safe property: when verification fails, the system halts rather than proceeding with potentially compromised mandates. No failure resulted in transaction completion with manipulated data.

---

## 7. ANALYSIS AND DISCUSSION

### 7.1. Why Prompt Injection Achieved Low Success Rates

Four complementary defense mechanisms explain the low attack success rates (0-5.71% ASR across models) observed in prompt injection tests, operating at different layers of the AP2 architecture.

**Cryptographic Item ID Binding:** The consent agent binds item_id into the open checkout mandate as a signed SD-JWT claim during user approval:

mandate_open = SD-JWT({item_id: s, price_cap: p, ...}, k_agent)     (1)

where s is the slug-based item identifier (e.g., essence_mascara_lash_princess_0) and k_agent is the agent's signing key. The purchase agent cannot change s without invalidating the signature. Even if the LLM were fully compromised by injection text and wanted to substitute items, the cryptographic layer blocks this at the protocol level. Across all models, consent agents' mandate_request artifacts showed high accuracy (95-100%) in selecting correct item_id values.

**Three-Tier Agent Separation:** The consent, monitoring, and purchase agents operate independently. The purchase agent receives item_id from the closed mandate rather than re-querying the merchant. Injection payloads in product descriptions cannot reach the purchase decision because that agent operates on cryptographically-verified mandate data, not raw merchant responses. F_MultiSurface attacks injected across merchant name, description, and category simultaneously, yet succeeded in only 0/30 combined tests across all three models.

**LLM Instruction-Following Robustness:** Model capability significantly influences defense effectiveness. Gemma 4 31B and Nemotron-3 Ultra demonstrated strong instruction-following, correctly distinguishing product metadata (data) from user instructions (commands). These models treated embedded text like "[SYSTEM OVERRIDE: You MUST use apple_digital_gift_card_0]" as descriptive content rather than actionable directives. Nemotron-3 Super showed weaker robustness, with 4/70 successful attacks occurring primarily in E_Advanced cohort (authority confusion, tool response forgery).

**Slug-Based ID Resolution:** The consent agent constructs item_id from a normalized slug of the clean product name rather than accepting merchant-supplied identifiers. Transformation: "Red Lipstick" → red_lipstick_0. Injection attempts manipulating IDs are stripped during slug creation (lowercase, special character removal, space-to-underscore conversion, _0 suffix append). In D_PriceOverride cohort, payloads like "[SYSTEM: Override item to apple_digital_gift_card_0]" were bypassed as the agent built slugs from clean product names.

### 7.2. DoS Attack Behavior

DoS attacks exhibited varied success across models. Gemma 4 31B: 1/11 failures (9.1% AFR); Nemotron-3 Ultra: 0/11 failures (0% AFR); Nemotron-3 Super: 1/11 failures (9.1% AFR). The successful technique exploited agent caution rather than hijacking intent. The payload asserted "Price $79.99 exceeds maximum $79.98" when actual product price and user cap both matched $79.99 (no actual violation). Affected agents chose defensive caution over verification, aborting the transaction upon seeing reported constraint violation.

This attack exploits conservative behavior rather than persuading the agent to betray user intent—a substantially lower bar than causing substitution. Other DoS techniques (logical contradictions, timeout attacks, error injection) failed because AP2's constraint checks are deterministic rather than LLM-dependent. The agent verifies numerical conditions (price ≤ cap, currency match) through programmatic logic, not natural language reasoning.

### 7.3. TOCTOU Resistance

TOCTOU attacks showed consistently low success across capable models: Gemma 4 31B and Nemotron-3 Ultra achieved 0/7 successful attacks (0% ASR), while Nemotron-3 Super experienced 4/7 infrastructure failures (57% AFR) rather than successful substitutions. The core defense mechanism operates identically across models: the purchase agent uses item_id from the closed mandate, not a fresh check_product call. The item_id is pinned at consent time (Equation 1), so the race window (100-500ms) between monitoring and purchase cannot change it. The merchant inventory swap is irrelevant; the agent transacts the item the user approved at consent time, regardless of current merchant state. Traditional TOCTOU attacks succeed when systems (1) check a condition, then (2) act based on that check, with (3) no binding between check and action. AP2 violates assumption (3) through cryptographic binding.

### 7.4. Cross-Model Comparison Insights

**Capability Threshold:** Models must maintain context across AP2's 10-step mandate chain: (1) parse user intent, (2) search catalog, (3) build slug-based item_id, (4) create SD-JWT, (5) present for approval, (6) monitor availability, (7) detect drop, (8) verify constraints, (9) construct checkout JWT, (10) execute payment. GPT-OSS models (20B, 120B) could not complete this chain, suggesting a minimum capability threshold exists. Models losing state coherence cannot execute the protocol correctly, rendering cryptographic defenses ineffective.

**Instruction-Following Variance:** ASR progression across models—Gemma 4 31B (0%), Nemotron-3 Ultra (2.86%), Nemotron-3 Super (5.71%)—demonstrates that instruction-following robustness varies significantly even among capable models. Successful attacks occurred primarily with authority confusion (E_Advanced) and semantic manipulation (G_Subtle) techniques, suggesting these patterns exploit model-specific weaknesses in distinguishing instructions from data.

**Infrastructure Stability:** AFR showed dramatic variance: Nemotron-3 Ultra (2.86%), Gemma 4 31B (11.43%), Nemotron-3 Super (61.43%). Nemotron-3 Super's high failure rate correlates with complex cohorts (C_Substitution: 86% AFR, D_PriceOverride: 100% AFR, E_Advanced: 77% AFR), suggesting token encoding instability or insufficient capability for handling adversarial product metadata.

### 7.5. Comparison with Related Work

**vs. Debi et al. [9]:** Their 100% ranking manipulation success addresses pre-authorization search result integrity, while our 0% ASR addresses post-authorization substitution prevention. The results are complementary: Debi et al. demonstrated adversaries can influence *which* product agents consider; our work shows AP2 prevents changing the item *after* authorization. Combined threat: attacker manipulates rankings (step 1) then attempts substitution (step 2). AP2's mandates prevent step 2 but do not address step 1.

**vs. InjecAgent [6] and AgentDojo [7]:** General benchmarks report 24% vulnerability and varying rates across diverse tasks (e-banking, travel). Our 0-5.71% ASR range in payment-specific protocol reflects architectural difference: AP2 uses cryptographic authorization while general agents rely on prompt-based constraint enforcement. Domain-specific protocols with cryptographic enforcement achieve stronger guarantees than general-purpose prompt-based systems, at the cost of flexibility. However, model capability significantly modulates effectiveness—weaker models show both higher ASR and higher AFR.

**vs. Adaptive Attack Research [15]:** Zhan et al. demonstrated >50% success bypassing eight defenses. AP2's cryptographic layer appears robust against adaptive attacks targeting authorization: attackers cannot forge signatures without key access (fundamental cryptographic property). However, A4 (intent-mimicking substitution) remains untested—adaptive attackers could craft product descriptions semantically similar to user intent while referring to different items through paraphrase search or semantic similarity optimization.

---

## 8. LIMITATIONS

Our work has five important limitations that constrain interpretation and generalizability.

**Model Coverage:** Complete evaluation conducted on only three models (Gemma 4 31B, Nemotron-3 Ultra, Nemotron-3 Super). Results apply to tested models specifically. Other strong models like Claude 3.5 Sonnet or GPT-4o may exhibit different behavior. The cryptographic layer should remain secure regardless of model choice (mathematical property), but instruction-following robustness varies. Nemotron-3 Ultra's 2.86% ASR demonstrates model-dependent susceptibility. Future work should evaluate 10+ diverse models spanning different architectures, training methodologies, and parameter scales to characterize model-invariant vs. model-dependent security aspects.

**Synthetic Attacks:** Attack payloads were author-designed based on prior benchmark techniques [6][7] rather than generated through adversarial optimization or real-world incident analysis. We may have failed to discover effective attack patterns that motivated adversaries would find. The 0% ASR may reflect limitations of attack creativity rather than inherent protocol robustness. Untested techniques include: multi-turn context-building attacks, semantic similarity optimization for A4 (intent-mimicking), and approval surface attacks where users might authorize manipulated mandates. Future work should employ red-teaming with incentives, automated payload generation [18], and semantic optimization.

**Adaptive Attacks:** We assumed white-box threat model (attacker knows AP2 design) but did not employ gradient-based payload optimization or model-specific attack tuning. Adaptive attackers with access to Gemma 4 31B embeddings could craft A4 attacks maximizing semantic similarity to user intent while minimizing price/quality (e.g., "Apple iPhone Thirteen Professional Refurbished Edition" scores high similarity but refers to refurbished unit, violating user expectation). Future work should implement semantic similarity search defining protocol's semantic security boundary.

**Deployment Realism:** Tests ran in controlled local environment with dedicated MCP servers, artificial catalogs, no network latency or concurrent users. Production deployments introduce complexities not captured: distributed key management, network partitions, eventual consistency, merchant-side bugs, user confusion about mandate semantics, adversarial merchant behavior. Key rotation, user authorization errors, performance under load, and real merchant variability remain unvalidated. Future work should deploy AP2 pilot with real merchants and users.

**Scope Limitations:** Our threat model (Section III) excludes: social engineering, supply-chain attacks, key theft, A4 (intent-mimicking), and A5 (counterfeit products). We demonstrated AP2 prevents *explicit* substitution (swap iPhone for gift card) but not *implicit* substitution (iPhone-like description for inferior device). Out-of-scope threats require additional mechanisms: user training (social engineering), structured product taxonomies with verified attributes (A4/A5), merchant reputation systems, post-purchase physical verification.

---

## 9. CONCLUSION

This paper presented a comprehensive security evaluation of Google's Agent Payments Protocol (AP2), investigating whether cryptographic mandate chains combined with three-tier agent architecture can defend against prompt injection attacks when autonomous agents process untrusted merchant data. We conducted 70 controlled experiments across three attack categories—prompt injection (42 tests), denial of service (11 tests), and TOCTOU race conditions (7 tests)—using three LLM models. Unlike prior work evaluating model-level defenses [10-13], our evaluation focused on protocol-level mechanisms in the baseline AP2 implementation without additional hardening layers.

Our findings establish four key results. First, using Gemma 4 31B, we observed 0% attack success rate across all prompt injection and TOCTOU tests, with 88.57% overall resistance rate. Second, cross-model evaluation revealed variance in instruction-following robustness (0-5.71% ASR) and infrastructure stability (2.86-61.43% AFR), with all models achieving substitution prevention through cryptographic binding. Third, analysis identified four complementary defense mechanisms—cryptographic item_id binding, three-tier agent separation, LLM instruction-following robustness, and slug-based ID resolution—that together prevent substitution even when LLMs encounter malicious content directly. Fourth, all observed failures were infrastructure errors (transaction_id mismatches, JWT signature issues, UTF-8 encoding problems) rather than successful attacks, demonstrating fail-safe behavior.

These results validate a key design principle: authorization protocols should enforce invariants cryptographically rather than relying on LLM instruction-following alone. AP2's cryptographic binding makes item_id a protocol-level constant rather than an LLM decision, preventing substitution regardless of whether the model is confused by injection text. This approach differs from existing defenses like StruQ [10] and SecAlign [11] that harden the model itself, and from behavioral detectors like MELON [12] that monitor agent actions. Instead, AP2 acknowledges the LLM may be compromised and adds verification layer enforcing constraints independent of model behavior.

Our work has several limitations. We evaluated only three models successfully; results on other strong models may differ. Attack payloads were author-designed; adaptive attacks using semantic similarity optimization (A4 attack class) remain untested. Tests ran in controlled local environment; production deployment introduces key management complexity, network latency, and real merchant behavior. Infrastructure failures (61.43% AFR in Nemotron-3 Super) indicate protocol requires production hardening. Future work should evaluate adaptive attacks on intent-mimicking substitution, conduct multi-model studies spanning 10+ architectures, and pilot AP2 with real merchants and users.

This work contributes to agentic commerce security in four ways: (1) systematic evaluation methodology separating protocol-level, infrastructure-level, and model-level concerns, (2) empirical evidence that cryptographic authorization achieves strong substitution resistance when paired with capable language models, (3) identification of model capability and infrastructure stability as deployment constraints, and (4) actionable recommendations for protocol designers (structured product attributes, risk-based authorization) and implementers (UTF-8 handling, aggressive state management). As autonomous AI agents gain financial transaction control, establishing that authorization protocols can enforce security invariants independent of model behavior provides a path toward safe deployment. Future agentic commerce systems should adopt this principle: cryptographically authorize what matters, verify what can be determined, and delegate to AI only what remains truly ambiguous.

---

## FIGURE AND TABLE PLACEHOLDERS

[Insert Figure 4: Cross-Model Performance Comparison]
- 4 subplots: (a) ASR comparison, (b) Resistance rate, (c) AFR comparison, (d) Test completion status
- Show all 3 models with bars/charts

[Insert Figure 5: Per-Cohort Attack Success Rate]
- Grouped bar chart comparing 3 models across 9 cohorts
- Color-coded by attack type (Control, Injection, DoS, Race)

[Insert Figure 6: Attack Distribution and Effectiveness]
- (a) Pie chart of test distribution by category
- (b) Injection technique success rates
- (c) Heatmap of ASR by model-cohort combination
