# Research Paper Template: Conclusion Section

## IX. CONCLUSION

### Structure: [4-5 paragraphs, ~400-500 words]

---

### Paragraph 1: Problem Restatement and Approach

**Template:**

> This paper presented a security evaluation of Google's Agent Payments Protocol (AP2), investigating whether [MAIN RESEARCH QUESTION - e.g., "cryptographic mandate chains combined with multi-tier agent architecture can defend against prompt injection attacks when autonomous agents process untrusted merchant data"]. We conducted [NUMBER] controlled experiments across [NUMBER] attack categories—[list: prompt injection, denial of service, TOCTOU]—using [NUMBER] LLM models spanning [parameter range]. Unlike prior work that evaluates model-level defenses ([citations]), our evaluation focused on [key distinction - e.g., "protocol-level mechanisms in the baseline AP2 implementation without additional hardening layers"].

**Variables to fill:**
- MAIN RESEARCH QUESTION
- NUMBER of experiments (70)
- Attack categories
- Models and parameter range
- Key distinction from prior work

---

### Paragraph 2: Key Findings

**Template:**

> Our primary findings establish [X] key results. First, [PRIMARY RESULT - e.g., "using Gemma 4 31B, we observed 0% attack success rate across 42 prompt injection tests and 7 TOCTOU tests, with an overall resistance rate of 88.57%"]. Second, [CROSS-MODEL FINDING - e.g., "cross-model evaluation revealed a minimum capability threshold: models below approximately 30B effective parameters could not execute AP2's multi-step protocol, while capable models achieved 0-5.71% ASR but exhibited variance in infrastructure stability (2.86-61.43% AFR)"]. Third, [MECHANISM FINDING - e.g., "analysis identified four complementary defense mechanisms—cryptographic item_id binding, three-tier agent separation, LLM instruction-following robustness, and slug-based ID resolution—that together prevent substitution even when the LLM encounters malicious content directly"]. Fourth, [FAILURE FINDING - e.g., "all observed failures were infrastructure errors (transaction_id mismatches, JWT signature issues, UTF-8 encoding problems) rather than successful attacks, demonstrating fail-safe behavior"].

**Variables to fill:**
- PRIMARY RESULT (your best model's ASR, resistance rate)
- CROSS-MODEL FINDING (capability threshold, model variance)
- MECHANISM FINDING (why defenses worked)
- FAILURE FINDING (AFR interpretation)

---

### Paragraph 3: Theoretical Contribution and Comparison

**Template:**

> These results validate a key design principle: [PRINCIPLE - e.g., "authorization protocols should enforce invariants cryptographically rather than relying on LLM instruction-following alone"]. [Explain mechanism - e.g., "AP2's cryptographic binding makes item_id a protocol-level constant rather than an LLM decision, preventing substitution regardless of whether the model is confused by injection text"]. This approach [compare to related work - e.g., "differs from existing defenses like StruQ [10] and SecAlign [11] that harden the model itself, and from behavioral detectors like MELON [12] that monitor agent actions. Instead, AP2 acknowledges the LLM may be compromised and adds a verification layer that enforces constraints independent of model behavior"]. Our findings both [align with X - e.g., "align with prior work showing LLMs are vulnerable to prompt injection [5][6]"] and [extend Y - e.g., "extend it by demonstrating that protocol-level cryptographic defenses can achieve strong protection in domain-specific contexts even when the underlying model is exposed to adversarial data"].

**Variables to fill:**
- PRINCIPLE (key lesson)
- Mechanism explanation
- Comparison to related work (2-3 papers)
- Alignment and extension points

---

### Paragraph 4: Limitations and Future Work

**Template:**

> Our work has several important limitations. [LIMITATION 1 - e.g., "We evaluated only three models successfully; results on other strong models like Claude 3.5 Sonnet or GPT-4o may differ"]. [LIMITATION 2 - e.g., "Attack payloads were author-designed; adaptive attacks using semantic similarity optimization (A4 attack class) remain untested"]. [LIMITATION 3 - e.g., "Tests ran in a controlled local environment; production deployment introduces key management complexity, network latency, and real merchant behavior"]. [LIMITATION 4 - e.g., "Infrastructure failures (61.43% AFR in Nemotron-3 Super) indicate the protocol requires production hardening for user-facing deployment"]. Future work should [FUTURE DIRECTION 1 - e.g., "evaluate adaptive attacks on intent-mimicking substitution, conduct multi-model studies spanning 10+ architectures, and pilot AP2 with real merchants and users"]. Additionally, [FUTURE DIRECTION 2 - e.g., "investigating defense-in-depth combinations of AP2's cryptographic layer with model-level hardening (SecAlign) and behavioral monitoring (MELON) could provide comprehensive protection across search, selection, and execution phases"].

**Variables to fill:**
- 4 key limitations (be specific)
- 2-3 future research directions
- Specific examples for each

---

### Paragraph 5: Practical Impact and Closing

**Template:**

> This work contributes to the emerging field of agentic commerce security in [NUMBER] ways: ([1]) [CONTRIBUTION 1 - e.g., "a systematic evaluation methodology for payment protocol security that separates protocol-level, infrastructure-level, and model-level concerns"], ([2]) [CONTRIBUTION 2 - e.g., "empirical evidence that cryptographic authorization can achieve strong substitution resistance when paired with capable language models"], ([3]) [CONTRIBUTION 3 - e.g., "identification of a minimum capability threshold (~30B parameters) constraining which models can deploy AP2"], and ([4]) [CONTRIBUTION 4 - e.g., "actionable recommendations for protocol designers (structured product attributes, risk-based authorization) and implementers (UTF-8 handling, aggressive state management)"]. As autonomous AI agents gain the ability to control financial transactions, [BROADER IMPACT - e.g., "establishing that authorization protocols can enforce security invariants independent of model behavior provides a path toward deploying such agents safely, though careful attention to capability thresholds and infrastructure stability remains essential"]. [FINAL SENTENCE - forward-looking, inspiring - e.g., "Future agentic commerce systems should adopt this principle: cryptographically authorize what matters, verify what can be determined, and delegate to AI only what remains truly ambiguous"].

**Variables to fill:**
- NUMBER of contributions (typically 3-4)
- Each contribution (one sentence each)
- BROADER IMPACT (why this matters)
- FINAL SENTENCE (memorable closing)

---

## Alternative Conclusion Structures

### Option 1: Problem-Solution-Impact (above template)
Best for: Papers where you solved a specific problem

### Option 2: Findings-Implications-Vision

**Paragraph structure:**
1. **Findings summary**: What we discovered (results)
2. **Implications**: What this means for the field (interpretation)
3. **Vision**: Where this leads (future research and deployment)

### Option 3: Question-Answer-Next Questions

**Paragraph structure:**
1. **Research questions**: What we asked
2. **Answers**: What we found
3. **New questions**: What we uncovered (next research)
4. **Recommendations**: What to do now

---

## Writing Guidelines

### DO:
- ✅ Start with the big picture (restate the problem)
- ✅ State findings clearly with numbers
- ✅ Explain WHY findings matter (mechanism)
- ✅ Compare to prior work
- ✅ Be honest about limitations
- ✅ Provide specific future directions
- ✅ End with inspiring vision
- ✅ Keep it concise (400-500 words for full conclusion)

### DON'T:
- ❌ Introduce new technical details
- ❌ Include tables or figures
- ❌ Cite new references (cite papers already discussed)
- ❌ Hedge excessively ("may suggest that perhaps...")
- ❌ Overclaim ("we proved", "completely secure")
- ❌ Just summarize results (add interpretation!)
- ❌ End with limitations (end with vision)

---

## Tone Guidance

### Confidence Level by Claim Type:

**Strong claims** (when supported by data):
- "We demonstrated that..."
- "Results establish..."
- "Analysis reveals..."

**Moderate claims** (when generalizing):
- "This suggests..."
- "Findings indicate..."
- "Evidence supports..."

**Weak claims** (when speculating):
- "This may indicate..."
- "One possible explanation..."
- "Future work should investigate whether..."

### Transition Words:

**Summarizing:** "In summary...", "Overall...", "To conclude..."
**Contrasting:** "However...", "Unlike...", "In contrast..."
**Adding:** "Additionally...", "Furthermore...", "Moreover..."
**Explaining:** "Specifically...", "In particular...", "For example..."
**Emphasizing:** "Importantly...", "Notably...", "Significantly..."

---

## Checklist Before Submitting

- [ ] Restated the main research question
- [ ] Provided specific numbers (ASR, resistance rate, etc.)
- [ ] Explained WHY results occurred (mechanisms)
- [ ] Compared to at least 2 related works
- [ ] Listed 3-4 concrete contributions
- [ ] Acknowledged 3-4 key limitations
- [ ] Suggested 2-3 specific future research directions
- [ ] Included practical recommendations for implementers
- [ ] Ended with forward-looking vision
- [ ] Word count: 400-500 (not too long)
- [ ] No new citations introduced
- [ ] Tone matches rest of paper
- [ ] Final sentence is memorable

---

## Example Closing Sentences (for inspiration)

**Technical/Precise:**
> "Future agentic systems should adopt this principle: cryptographically enforce authorization invariants, programmatically verify deterministic constraints, and delegate only ambiguous decisions to language models."

**Impact-Focused:**
> "As AI agents gain financial authority, establishing that security properties can be enforced independent of model behavior provides a foundation for safe deployment at scale."

**Vision/Research:**
> "The path forward combines cryptographic authorization, model-level hardening, and semantic verification—a defense-in-depth approach that protects users across search, selection, and execution phases of autonomous commerce."

**Balanced/Realistic:**
> "While our results demonstrate strong protocol-level defenses, the capability threshold and infrastructure stability requirements highlight that agentic commerce security depends on careful model selection and production hardening as much as protocol design."

---

## Common Mistakes to Avoid

1. **The "repeat results" conclusion**: Don't just restate Section VI
   - ❌ "We tested 70 scenarios. 55 purchases completed. ASR was 0%."
   - ✅ "Results validate that cryptographic binding prevents substitution (0% ASR)"

2. **The "everything is perfect" conclusion**: Acknowledge gaps
   - ❌ "AP2 is completely secure against all attacks"
   - ✅ "AP2's baseline defenses prevent substitution but require capable models"

3. **The "future work is everything" conclusion**: Be selective
   - ❌ "Future work should test more models, more attacks, real deployment, multimodal, adaptive, cross-protocol, user studies..."
   - ✅ "Three high-priority directions: adaptive A4 attacks, multi-model evaluation, and production pilot"

4. **The "apologetic" conclusion**: Own your contributions
   - ❌ "Despite limitations, we hope this small study might be somewhat useful"
   - ✅ "This work establishes protocol-level cryptographic defenses can achieve strong guarantees in agentic commerce"

5. **The "cliffhanger" conclusion**: Provide closure
   - ❌ "Whether AP2 is secure remains an open question"
   - ✅ "For tested models and attack classes, AP2's baseline defenses demonstrate strong resistance (88.57%)"
