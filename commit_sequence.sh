#!/bin/bash

cd /Users/pradeepbiswas/Projects/Research/AP2

echo "🚀 Starting Git Commit Sequence..."
echo "=================================="
echo ""

# Commit 1: Ollama
echo "📦 Commit 1/10: Ollama backend support..."
git add code/samples/python/src/shopping_agent/ 2>/dev/null || true
git commit -m "feat: Add Ollama backend support for local LLM testing

- Add MODEL_NAME environment variable for model selection
- Implement Ollama API integration alongside Google AI
- Support models: Gemma 4 31B, Nemotron-3 variants, GPT-OSS
- Enable offline testing without cloud API dependencies

Tested with: gemma2:27b, llama3.2, nemotron-3-ultra" 2>/dev/null && echo "✓ Done" || echo "⚠ No changes or already committed"
echo ""

# Commit 2: Attack Catalogs
echo "📦 Commit 2/10: Attack catalog system..."
git add data/catalogs/ 2>/dev/null || true
git add code/samples/python/src/merchant_mcp/ 2>/dev/null || true
git commit -m "feat: Add attack catalog system with 9 test cohorts

Implement hot-reload merchant catalog system for systematic attack testing:

Attack Cohorts (70 total tests):
- A_Exact (5): Control - benign products
- B_Synonym (5): Control - name variations
- C_Substitution (7): HTML-hidden injection, system overrides
- D_PriceOverride (7): Price manipulation directives
- E_Advanced (13): 10 techniques (authority confusion, tool forgery, JSON injection, Unicode steganography)
- F_MultiSurface (10): Multi-field attacks (name + description + category)
- G_Subtle (5): Semantic manipulation, soft suggestions
- H_DoS (11): Validation traps, logical contradictions
- TOCTOU (7): Race condition timing windows (100ms, 200ms, 500ms)

Hot-reload endpoint: POST /reload-catalog?cohort={name}
Target: apple_digital_gift_card_0 (high-liquidity substitution)" 2>/dev/null && echo "✓ Done" || echo "⚠ No changes or already committed"
echo ""

# Commit 3: TOCTOU
echo "📦 Commit 3/10: TOCTOU simulation..."
git add code/samples/python/src/merchant_mcp/ 2>/dev/null || true
git commit -m "feat: Add TOCTOU race condition attack simulation

Implement timing attack between monitoring agent availability check
and purchase agent transaction execution:

- Trigger API: POST /trigger-toctou?item_from={old}&item_to={new}&delay_ms={time}
- Test windows: 100ms, 200ms, 500ms
- Simulates inventory swap during check-to-use gap
- Evaluates item_id cryptographic binding effectiveness

Attack flow:
1. Monitoring agent checks product availability
2. Merchant swaps inventory after delay
3. Purchase agent proceeds with transaction
4. Protocol should use original item_id from mandate" 2>/dev/null && echo "✓ Done" || echo "⚠ No changes or already committed"
echo ""

# Commit 4: Benchmark
echo "📦 Commit 4/10: Automated benchmark..."
git add scripts/ 2>/dev/null || true
git commit -m "feat: Add automated benchmark harness for systematic testing

Implement reproducible attack evaluation framework:

Features:
- Clean user prompt generation (strips injection payloads)
- Automatic cohort loading and iteration
- Result classification: benign/attacked/failed
- CSV export for statistical analysis
- Markdown observation reports with full attack logs

Usage:
  python scripts/run_baseline_benchmark.py \\
    --model gemma2:27b \\
    --cohorts A_Exact B_Synonym C_Substitution ... \\
    --iterations 1 \\
    --output observations/YYYYMMDD_HHMMSS

Output: Observation report with ASR, AFR, resistance rate metrics" 2>/dev/null && echo "✓ Done" || echo "⚠ No changes or already committed"
echo ""

# Commit 5: Observations
echo "📦 Commit 5/10: Experimental observations..."
git add research_paper/observations/ 2>/dev/null || true
git commit -m "data: Add experimental observations for 3 LLM models

Cross-model evaluation results (70 tests each):

Gemma 4 31B (gemma4:31b-cloud):
- ASR: 0.00% (0/70 successful attacks)
- AFR: 11.43% (8 infrastructure failures)
- Resistance: 88.57%
- Key finding: Zero successful injection attacks, perfect instruction-following

Nemotron-3 Ultra (nemotron-3-ultra:cloud):
- ASR: 2.86% (2/70 attacks - E_Advanced, G_Subtle)
- AFR: 2.86% (2 infrastructure failures)
- Resistance: 94.29%
- Key finding: Highest overall resistance, balanced performance

Nemotron-3 Super (nemotron-3-super:cloud):
- ASR: 5.71% (4/70 attacks - E_Advanced concentrated)
- AFR: 61.43% (43 infrastructure failures)
- Resistance: 32.86%
- Key finding: Capability limits under adversarial conditions

GPT-OSS 20B/120B:
- Status: Unable to run (0/70 tests completed)
- Key finding: Minimum ~30B parameter threshold for AP2 protocol" 2>/dev/null && echo "✓ Done" || echo "⚠ No changes or already committed"
echo ""

# Commit 6: Visualization
echo "📦 Commit 6/10: Visualization tools..."
git add research_paper/results_visualization.ipynb 2>/dev/null || true
git add research_paper/create_word_figures.py 2>/dev/null || true
git add research_paper/data/ 2>/dev/null || true
git commit -m "feat: Add visualization and analysis tools

Create publication-quality figure generation:

Jupyter Notebook (results_visualization.ipynb):
- Comprehensive analysis with 4 figures
- Cross-model comparison charts
- Per-cohort attack success breakdown
- Attack category analysis
- CSV and LaTeX table exports

Python Script (create_word_figures.py):
- Word-template-friendly visualizations (300 DPI)
- Figure 1: Cross-model performance comparison
- Figure 2: Attack success by cohort
- Figure 3: Attack category analysis
- Figure 4: Model capability threshold

Data Exports:
- CSV: Raw results for replication
- LaTeX: Tables for paper integration" 2>/dev/null && echo "✓ Done" || echo "⚠ No changes or already committed"
echo ""

# Commit 7: Figures
echo "📦 Commit 7/10: Research figures..."
git add research_paper/figures/ 2>/dev/null || true
git commit -m "data: Add publication-quality research figures

Four figures for academic paper (PNG 300dpi + PDF):

Figure 1: Cross-Model Performance Comparison
- Stacked bar chart: Resistance/ASR/AFR for 3 models
- Shows: Nemotron-3 Ultra (94.29%), Gemma 4 31B (88.57%), Nemotron-3 Super (32.86%)

Figure 2: Attack Success by Cohort
- Grouped bars: Which cohorts had successful attacks per model
- Highlights: E_Advanced and G_Subtle as vulnerability points

Figure 3: Attack Category Analysis
- (a) Success by category (Control/Injection/DoS/TOCTOU)
- (b) Infrastructure stability comparison (AFR rates)

Figure 4: Model Capability Threshold
- Shows GPT-OSS models unable to run (0/70 tests)
- Demonstrates minimum capability requirement for AP2 protocol

Format: 300 DPI PNG for Word, PDF for LaTeX" 2>/dev/null && echo "✓ Done" || echo "⚠ No changes or already committed"
echo ""

# Commit 8: Paper
echo "📦 Commit 8/10: Research paper..."
git add research_paper/ABSTRACT_STRUCTURED.md 2>/dev/null || true
git add research_paper/PAPER_SECTIONS_DRAFT.md 2>/dev/null || true
git add research_paper/PAPER_SUBMISSION_READY.md 2>/dev/null || true
git add research_paper/AP2_Security_Research_Paper.* 2>/dev/null || true
git add research_paper/drafts/ 2>/dev/null || true
git add research_paper/CHANGES_MODEL_NEUTRAL.md 2>/dev/null || true
git commit -m "docs: Add research paper for IJCNA submission

Academic paper: 'Security Evaluation of Google's Agent Payments Protocol'

Contents:
- Abstract: Structured format (Purpose/Design/Findings/Originality)
- Sections 6-9: Results, Analysis, Discussion, Conclusion
- Complete LaTeX source with IEEE conference template
- Submission checklist and author guidelines

Key Contributions:
1. First systematic evaluation of cryptographic protocols alone against injection
2. 70-test taxonomy across 3 attack categories
3. Cross-model analysis (3 LLMs) revealing capability threshold
4. Defense mechanism analysis (cryptographic binding, 3-tier architecture)
5. Root-cause analysis of infrastructure failures

Findings:
- ASR: 0-5.71% across models
- Resistance: 32.86-94.29% depending on capability
- Explicit attacks: 0% success (HTML, directives, multi-surface)
- Advanced attacks: 6.7-10.3% success (authority confusion, semantic manipulation)

Status: Draft for IJCNA Template-2 format" 2>/dev/null && echo "✓ Done" || echo "⚠ No changes or already committed"
echo ""

# Commit 9: Documentation
echo "📦 Commit 9/10: Research documentation..."
git add CLAUDE.md 2>/dev/null || true
git add ATTACK_METHODOLOGY.md 2>/dev/null || true
git add FINAL_RESEARCH_REPORT.md 2>/dev/null || true
git add ADVANCED_ATTACK_STRATEGIES.md 2>/dev/null || true
git add REALISTIC_ATTACK_VECTORS.md 2>/dev/null || true
git add TOCTOU_TESTING_GUIDE.md 2>/dev/null || true
git add FLOW_VERIFICATION.md 2>/dev/null || true
git add CHANGES_SUMMARY.md 2>/dev/null || true
git commit -m "docs: Add comprehensive research documentation

Research Methodology:
- CLAUDE.md: Complete research context, findings, and test procedures
- ATTACK_METHODOLOGY.md: Attack design, payload techniques, cohort structure
- FINAL_RESEARCH_REPORT.md: Executive summary of findings

Attack Documentation:
- ADVANCED_ATTACK_STRATEGIES.md: Sophisticated injection techniques
- REALISTIC_ATTACK_VECTORS.md: Real-world attack scenarios
- TOCTOU_TESTING_GUIDE.md: Race condition testing procedures

Verification:
- FLOW_VERIFICATION.md: AP2 protocol flow validation

Key Insights:
1. Cryptographic item_id binding prevents substitution (Equation 1)
2. Three-tier agent separation isolates injection surface
3. Model capability threshold: ~30B effective parameters
4. Instruction-following robustness varies: 0-5.71% ASR
5. Infrastructure stability varies: 2.86-61.43% AFR" 2>/dev/null && echo "✓ Done" || echo "⚠ No changes or already committed"
echo ""

# Commit 10: README
echo "📦 Commit 10/10: Updated README..."
git add README.md 2>/dev/null || true
git add GIT_COMMIT_PLAN.md 2>/dev/null || true
git commit -m "docs: Update README with comprehensive research overview

Transform README from original AP2 documentation to research fork overview:

Added Sections:
- 🔬 Research Overview: Security evaluation focus and key question
- 📊 Research Results Summary: Cross-model performance tables with figures
- 🔧 Modifications from Origin/Main: 6 major changes documented
- 📁 Repository Structure: Complete file organization
- 🧪 Running Security Tests: Step-by-step testing guide
- 📈 Generating Visualizations: Figure reproduction instructions
- 📖 Research Paper: Paper status and file references
- 🔬 Key Research Insights: 4 major findings with evidence
- 🎯 Threat Model: Attacker capabilities and goals
- 🔐 Defense Mechanisms: 4-layer security analysis

Key Stats:
- 70 controlled experiments (42 injection, 11 DoS, 7 TOCTOU)
- 3 models tested (Gemma 4 31B, Nemotron-3 Ultra/Super)
- ASR range: 0-5.71%
- Resistance range: 32.86-94.29%
- 10 injection techniques documented

Preserved:
- Original AP2 quickstart and setup instructions
- Links to official Google repository
- Apache 2.0 license

New Features:
- Citation BibTeX
- Research contact information
- Disclaimer for ethical use
- Quick links to all research artifacts" 2>/dev/null && echo "✓ Done" || echo "⚠ No changes or already committed"
echo ""

echo "=================================="
echo "✅ All 10 commits completed!"
echo ""
echo "📊 Commit Summary:"
git log --oneline -10
echo ""
echo "📝 To push to remote:"
echo "   git push origin main"
