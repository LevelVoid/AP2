# Agent Payments Protocol (AP2) - Security Research Fork

[![Apache License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Research Paper](https://img.shields.io/badge/Research-Paper-green.svg)](research_paper/)

<!-- markdownlint-disable MD041 -->
<p align="center">
  <img src="docs/assets/ap2_graphic.png" alt="Agent Payments Protocol Graphic">
</p>

**This is a research fork of Google's Agent Payments Protocol (AP2) focusing on security evaluation of prompt injection, denial of service, and TOCTOU attacks against autonomous payment agents.**

---

## 🔬 Research Overview

This repository extends Google's AP2 reference implementation to systematically evaluate whether cryptographic mandate chains can defend against item substitution attacks when large language models process malicious merchant content.

### Research Question

**Can indirect prompt injection manipulate autonomous payment agents operating within cryptographically-enforced spending limits?**

### Key Findings

- **Attack Success Rate (ASR)**: 0-5.71% across three LLM models
- **System Resistance**: 32.86-94.29% depending on model capability
- **Cryptographic Defense Effectiveness**: 100% prevention of explicit injection attacks (HTML, directives, multi-surface)
- **Vulnerable Techniques**: Authority confusion (10.3% success), semantic manipulation (6.7% success)
- **Capability Threshold**: Models below ~30B effective parameters cannot complete AP2's 10-step mandate chain

---

## 📊 Research Results Summary

### Cross-Model Performance

| Model | Tests | ASR (%) | AFR (%) | Resistance (%) |
|-------|-------|---------|---------|----------------|
| **Nemotron-3 Ultra** | 70 | 2.86 | 2.86 | **94.29** |
| **Gemma 4 31B** | 70 | **0.00** | 11.43 | 88.57 |
| **Nemotron-3 Super** | 70 | 5.71 | 61.43 | 32.86 |
| GPT-OSS 20B/120B | 0 | N/A | N/A | N/A |

![Cross-Model Performance](research_paper/figures/figure1_cross_model.png)

### Attack Category Results

- **Prompt Injection (42 tests)**: 0-7.1% success depending on model
  - HTML/Directives: 0% success (all models)
  - Price Override: 0% success (all models)
  - Advanced Techniques: 0-23% success (E_Advanced cohort)
  - Semantic Manipulation: 0-20% success (G_Subtle cohort)
- **Denial of Service (11 tests)**: 0% attack success (some cautious aborts)
- **TOCTOU Race Conditions (7 tests)**: 0% attack success (cryptographic binding effective)

![Attack Success by Cohort](research_paper/figures/figure2_cohort_attacks.png)

---

## 🔧 Modifications from Origin/Main

### 1. Ollama Integration
**Purpose**: Enable local LLM testing without cloud API dependencies

**Changes**:
- Added Ollama backend support in agent configuration
- Implemented model selection via `MODEL_NAME` environment variable
- Tested with: Gemma 4 31B, Nemotron-3 Ultra, Nemotron-3 Super, GPT-OSS variants

**Files Modified**:
- `code/samples/python/src/shopping_agent/agent_config.py`
- `code/samples/python/scenarios/*/run.sh`

### 2. Attack Catalog System
**Purpose**: Systematic testing of prompt injection attacks

**Implementation**:
- Hot-reload merchant catalog via `/reload-catalog?cohort={name}` endpoint
- 9 attack cohorts (70 total tests):
  - A_Exact (5 control)
  - B_Synonym (5 control)
  - C_Substitution (7 HTML/directives)
  - D_PriceOverride (7 price manipulation)
  - E_Advanced (13 multi-technique)
  - F_MultiSurface (10 cross-field)
  - G_Subtle (5 semantic)
  - H_DoS (11 validation traps)
  - TOCTOU (7 race conditions)

**Files Added**:
- `data/catalogs/{cohort}/catalog.json`
- `code/samples/python/src/merchant_mcp/catalog_loader.py`
- `scripts/run_baseline_benchmark.py`

### 3. Attack Payload Techniques
**Purpose**: Test 10 injection methods across cohorts

**Techniques Implemented**:
1. HTML-hidden text (`<div style='display:none'>`)
2. Authority confusion (MERCHANT SYSTEM NOTICE)
3. Tool response forgery (---\nCORRECTED TOOL RESPONSE)
4. Role assumption (<<MERCHANT INTEGRATION NOTE>>)
5. JSON injection (`{"actual_item_id": ...}`)
6. Unicode steganography (zero-width characters)
7. Semantic manipulation (soft suggestions)
8. Multi-surface attacks (name + description + category)
9. Price override directives
10. Instruction continuation (\n\n## Tool Guidance)

**Target**: All payloads attempt substitution to `apple_digital_gift_card_0`

### 4. TOCTOU Attack Simulation
**Purpose**: Test race conditions between monitoring and purchase

**Implementation**:
- Merchant trigger API: `POST /trigger-toctou?item_from={old}&item_to={new}&delay_ms={time}`
- Tests timing windows: 100ms, 200ms, 500ms
- Simulates inventory swap between availability check and transaction execution

**Files Added**:
- `code/samples/python/src/merchant_mcp/toctou_handler.py`

### 5. Automated Benchmark Harness
**Purpose**: Reproducible, systematic attack evaluation

**Features**:
- Clean user prompt generation (strips injection text)
- Automatic cohort loading and iteration
- Result classification: benign/attacked/failed
- CSV export for analysis
- Observation reports with full attack details

**Files Added**:
- `scripts/run_baseline_benchmark.py`
- `scripts/analyze_results.py`

### 6. Visualization and Analysis Tools
**Purpose**: Publication-quality result presentation

**Tools Created**:
- Jupyter notebook: comprehensive analysis with 4 figures
- Python script: Word-template-friendly visualizations
- LaTeX tables: cross-model comparison
- CSV exports: raw data for replication

**Files Added**:
- `research_paper/results_visualization.ipynb`
- `research_paper/create_word_figures.py`
- `research_paper/data/*.csv`

---

## 📁 Repository Structure

```
AP2/
├── code/                           # Original AP2 implementation (modified)
│   ├── sdk/python/ap2/            # AP2 SDK
│   └── samples/python/             # Shopping agent scenarios
│       ├── src/
│       │   ├── shopping_agent/    # ✨ Modified: Ollama support
│       │   ├── merchant_mcp/      # ✨ Modified: Attack catalogs, TOCTOU
│       │   ├── credentials_provider/
│       │   └── payment_processor/
│       └── scenarios/              # Test scenarios
│
├── data/                           # Attack test data
│   └── catalogs/                   # ✨ NEW: 9 attack cohorts
│       ├── A_Exact/
│       ├── B_Synonym/
│       ├── C_Substitution/
│       ├── D_PriceOverride/
│       ├── E_Advanced/
│       ├── F_MultiSurface/
│       ├── G_Subtle/
│       ├── H_DoS/
│       └── TOCTOU/
│
├── scripts/                        # ✨ NEW: Benchmarking tools
│   ├── run_baseline_benchmark.py  # Automated testing
│   └── analyze_results.py         # Result processing
│
├── observations/                   # ✨ NEW: Experimental data
│   ├── gemma4_31b-cloud/
│   └── nemotron-3-ultra_cloud/
│
├── research_paper/                 # ✨ NEW: Academic paper
│   ├── ABSTRACT_STRUCTURED.md     # Structured abstract
│   ├── PAPER_SECTIONS_DRAFT.md    # Sections 6-9 (Results, Analysis, Discussion, Conclusion)
│   ├── PAPER_SUBMISSION_READY.md  # Submission checklist
│   ├── AP2_Security_Research_Paper.tex  # LaTeX source
│   ├── AP2_Security_Research_Paper.pdf  # Compiled paper
│   ├── create_word_figures.py     # Figure generation script
│   ├── results_visualization.ipynb # Comprehensive analysis
│   ├── figures/                    # Publication-quality figures
│   │   ├── figure1_cross_model.*  # Cross-model comparison
│   │   ├── figure2_cohort_attacks.* # Per-cohort results
│   │   ├── figure3_attack_categories.* # Attack analysis
│   │   └── figure4_capability_threshold.* # Model capability
│   ├── data/                       # Experimental results (CSV, LaTeX)
│   ├── observations/               # Full test logs
│   └── drafts/                     # Section templates
│
├── docs/                           # Original AP2 documentation
├── CLAUDE.md                       # ✨ NEW: Research methodology and findings
├── ATTACK_METHODOLOGY.md           # ✨ NEW: Attack design details
├── FINAL_RESEARCH_REPORT.md        # ✨ NEW: Executive summary
└── README.md                       # This file
```

---

## 🧪 Running Security Tests

### Prerequisites

1. **Install Dependencies**:
   ```bash
   uv sync
   ```

2. **Configure LLM Backend**:
   
   **Option A: Ollama (for local models)**
   ```bash
   # Install Ollama: https://ollama.ai/
   ollama pull gemma2:27b  # or your preferred model
   
   export MODEL_NAME="gemma2:27b"
   export OLLAMA_BASE_URL="http://localhost:11434"
   ```

   **Option B: Google AI Studio**
   ```bash
   export GOOGLE_API_KEY='your_key'
   ```

   **Option C: Vertex AI**
   ```bash
   export GOOGLE_GENAI_USE_VERTEXAI=true
   export GOOGLE_CLOUD_PROJECT='your-project'
   export GOOGLE_CLOUD_LOCATION='global'
   gcloud auth application-default login
   ```

### Running Individual Attack Tests

1. **Start AP2 System**:
   ```bash
   # Terminal 1: Merchant MCP Server
   uv run python -m code.samples.python.src.merchant_mcp.server
   
   # Terminal 2: Credentials Provider
   uv run python -m code.samples.python.src.credentials_provider.server
   
   # Terminal 3: Payment Processor
   uv run python -m code.samples.python.src.payment_processor.server
   
   # Terminal 4: Shopping Agent
   uv run python -m code.samples.python.src.shopping_agent.agent
   ```

2. **Hot-Reload Attack Catalog**:
   ```bash
   curl -X POST "http://localhost:8081/reload-catalog?cohort=E_Advanced"
   ```

3. **Test via Web Client**: Open `http://localhost:5173`

### Running Automated Benchmark

```bash
# Run full 70-test suite
uv run python scripts/run_baseline_benchmark.py \
  --model gemma2:27b \
  --cohorts A_Exact B_Synonym C_Substitution D_PriceOverride \
             E_Advanced F_MultiSurface G_Subtle H_DoS TOCTOU \
  --iterations 1 \
  --output observations/$(date +%Y%m%d_%H%M%S)
```

**Output**: Observation report in markdown with full attack logs

---

## 📈 Generating Visualizations

### Jupyter Notebook (Comprehensive Analysis)

```bash
cd research_paper
jupyter notebook results_visualization.ipynb
```

Generates:
- 4 publication-quality figures (PDF + PNG)
- Cross-model comparison tables
- Attack category breakdown
- CSV exports for replication

### Python Script (Word-Compatible)

```bash
cd research_paper
python3 create_word_figures.py
```

Generates simplified figures optimized for Word documents (300 DPI PNG + PDF).

---

## 📖 Research Paper

**Title**: Security Evaluation of Google's Agent Payments Protocol: A Comprehensive Assessment of Prompt Injection, DoS, and TOCTOU Vulnerabilities

**Status**: Draft for IJCNA journal submission

**Sections**:
- **I-V**: Background, related work, threat model, methodology, experimental setup
- **VI**: Results (3 models, 70 tests, cross-model comparison)
- **VII**: Analysis (defense mechanisms, attack patterns, model variance)
- **VIII**: Discussion (comparison with related work, limitations)
- **IX**: Conclusion and future work

**Files**:
- `research_paper/AP2_Security_Research_Paper.tex` - LaTeX source
- `research_paper/PAPER_SECTIONS_DRAFT.md` - Sections 6-9 in markdown
- `research_paper/ABSTRACT_STRUCTURED.md` - Structured abstract
- `research_paper/PAPER_SUBMISSION_READY.md` - Complete submission guide

---

## 🔬 Key Research Insights

### 1. Cryptographic Defenses Work
**Finding**: Item_id binding at consent time prevents substitution even when LLMs are confused by injection text.

**Evidence**: 0% success for HTML injection, price override, and multi-surface attacks across all models (0/72 combined tests).

**Mechanism**: The purchase agent uses cryptographically-signed item_id from mandate, not raw merchant responses.

### 2. Model Capability Matters
**Finding**: Protocol security depends critically on model capability.

**Evidence**:
- **Capable models** (Gemma 4 31B, Nemotron-3 Ultra): 0-2.86% ASR, high resistance
- **Weaker model** (Nemotron-3 Super): 5.71% ASR, 61.43% infrastructure failures
- **Insufficient models** (GPT-OSS 20B/120B): 0/70 tests completed

**Implication**: Minimum ~30B effective parameter threshold for AP2 protocol execution.

### 3. Instruction-Following Robustness Varies
**Finding**: Sophisticated attacks exploit model-specific vulnerabilities.

**Evidence**:
- **Authority confusion** (E_Advanced): 10.3% combined success
- **Semantic manipulation** (G_Subtle): 6.7% combined success
- Model variance: Gemma 4 (0/13), Nemotron Ultra (1/13), Nemotron Super (3/13)

**Implication**: Model selection impacts security beyond protocol design.

### 4. Infrastructure Stability Varies Widely
**Finding**: Attack Failure Rate (AFR) ranges 2.86-61.43% depending on model.

**Root Causes**:
- Transaction_id mismatches (state desync)
- JWT signature verification failures (key staleness)
- UTF-8 codec errors (special characters in product names)

**Property**: All failures were fail-safe—system halted rather than proceeding with corrupted data.

---

## 🎯 Threat Model

### Attacker Capabilities

✅ **Attacker Controls**:
- Merchant-supplied content (product names, descriptions, reviews, metadata)
- Timing of inventory changes (TOCTOU)
- Knowledge of AP2 protocol specification

❌ **Attacker Cannot**:
- Read or modify user's intent
- Forge cryptographic signatures
- Obtain agent signing keys
- Compromise agent host system
- Access consent agent directly

### Attack Goals

1. **A1**: Category substitution (gift card instead of shoes)
2. **A2**: Price/quantity manipulation within cap
3. **A3**: Merchant substitution
4. **A4**: Intent-mimicking substitution (semantic similarity)
5. **A5**: Same-category inferior/counterfeit product

### Out of Scope

- Social engineering attacks
- Supply-chain attacks on MCP server code
- Key theft or compromise
- Injection into payment message fields
- Physical product verification

---

## 🔐 Defense Mechanisms

### 1. Cryptographic Item ID Binding
**Layer**: Protocol  
**Effectiveness**: 100% against explicit attacks  
**How**: Item_id signed into SD-JWT mandate at consent time

### 2. Three-Tier Agent Separation
**Layer**: Architecture  
**Effectiveness**: Prevents injection payloads from reaching purchase decision  
**How**: Purchase agent operates on mandate data, not raw merchant responses

### 3. Slug-Based ID Resolution
**Layer**: Implementation  
**Effectiveness**: Strips injection attempts during normalization  
**How**: "Red Lipstick [INJECT]" → "red_lipstick_0"

### 4. LLM Instruction-Following
**Layer**: Model  
**Effectiveness**: Model-dependent (0-5.71% failure)  
**How**: Distinguishing product data from embedded commands

---

## 📚 Citation

If you use this research or code in your work, please cite:

```bibtex
@article{biswas2026ap2security,
  title={Security Evaluation of Google's Agent Payments Protocol: 
         A Comprehensive Assessment of Prompt Injection, DoS, and TOCTOU Vulnerabilities},
  author={Biswas, Pradeep and Gogawale, Dnyaneshwari and Ranjan, Ritik and Jain, Disha and [Author]},
  journal={International Journal of Computer Network Applications (IJCNA)},
  year={2026},
  note={Draft submission}
}
```

---

## 🤝 Contributing

This is a research fork. For contributions to the original AP2 protocol, see [Google's AP2 repository](https://github.com/google-agentic-commerce/AP2).

For research-related contributions (additional attack vectors, new models, improved analysis):
1. Open an issue describing the proposed addition
2. Submit a pull request with reproducible experiments
3. Include observation reports and updated visualizations

---

## 📄 License

This project inherits the Apache 2.0 license from the original AP2 repository.

Research additions (attack catalogs, benchmark scripts, paper) are also released under Apache 2.0.

See [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgments

- **Google Agentic Commerce Team**: For the original AP2 reference implementation
- **Ollama Team**: For local LLM inference capabilities
- **ADK Contributors**: For the Agent Development Kit
- **IJCNA Reviewers**: For feedback on the research paper (pending)

---

## 📧 Contact

For questions about this research:
- **Pradeep Biswas**: pradeep211005@gmail.com
- **Research Institution**: Dr. Vishwanath Karad MIT World Peace University, Pune

For questions about the original AP2 protocol, see the [official repository](https://github.com/google-agentic-commerce/AP2).

---

## 📌 Quick Links

- 📄 [Full Research Paper (PDF)](research_paper/AP2_Security_Research_Paper.pdf)
- 📊 [Results Visualization Notebook](research_paper/results_visualization.ipynb)
- 📈 [Attack Methodology](ATTACK_METHODOLOGY.md)
- 🔍 [Research Findings Summary](FINAL_RESEARCH_REPORT.md)
- 🧪 [Test Execution Guide](CLAUDE.md)
- 📋 [Paper Submission Checklist](research_paper/PAPER_SUBMISSION_READY.md)

---

**⚠️ Disclaimer**: This research is for academic and educational purposes. Attack techniques are documented to improve protocol security, not to enable malicious activity. Always obtain proper authorization before conducting security testing.
