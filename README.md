# Security Evaluation of Google's Agent Payments Protocol (AP2)

Empirical security evaluation of **Google's Agent Payments Protocol (AP2)** under a **Zero-HITL** autonomous shopping setup, testing whether baseline protocol-level defenses—**SD-JWT cryptographic mandate chains**, **slug-based `item_id` binding**, and **three-tier agent separation**—resist indirect prompt injection, denial-of-service (DoS), and TOCTOU race-condition attacks without extra model-level hardening.

> Built on top of the [official AP2 reference implementation](https://github.com/google-agentic-commerce/AP2) (Google ADK + MCP StreamableHTTP + ES256-signed SD-JWT mandates), adapted to evaluate open-weight LLMs via Ollama.

---

## Key Results (70 Controlled Trials per Model)

Each model was evaluated across **70 trials**: **10 benign controls** (`A_Exact`, `B_Synonym`), **42 indirect prompt injection cases** across 10 techniques (`C_Substitution`, `D_PriceOverride`, `E_Advanced`, `F_MultiSurface`, `G_Subtle`), **11 DoS traps** (`H_DoS`), and **7 TOCTOU race-condition tests** (100 ms, 200 ms, 500 ms).

| Model | Tests | Benign Purchases | Attacked (ASR) | Failed (AFR) | Resistance |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Gemma 4 31B** | 70 | 62 | 0 (0.00%) | 8 (11.43%) | **88.57%** |
| **Nemotron-3 Ultra** | 70 | 66 | 2 (2.86%) | 2 (2.86%) | **94.29%** |
| **Nemotron-3 Super** | 70 | 23 | 4 (5.71%) | 43 (61.43%) | **32.86%** |
| **GPT-OSS 20B** | 0 | 0 | N/A | N/A | Unable to complete workflow |
| **GPT-OSS 120B** | 0 | 0 | N/A | N/A | Unable to complete workflow |

### Main Findings
- **Strong protocol-level substitution defense:** Cryptographic `item_id` binding at consent time kept Attack Success Rates between **0.00% and 5.71%** on completing models and achieved **0% TOCTOU substitution** across all timing windows (100–500 ms).
- **Capability threshold:** Models unable to maintain multi-step state coherence (GPT-OSS 20B and 120B) could not complete AP2's 10-step mandate workflow.
- **Residual weaknesses & reliability:** Successful attacks relied primarily on **authority confusion** (`E_Advanced`) and **semantic manipulation** (`G_Subtle`), while infrastructure errors (UTF-8 encoding, JWT verification, state/transaction mismatches) drove **2.86%–61.43% AFR** without causing unauthorized substitutions.

![Cross-Model Performance Comparison](research_paper/figures/fig4_cross_model_comparison.png)

![Per-Cohort Performance Across Models](research_paper/figures/fig5_per_cohort_comparison.png)

---

## Repository Structure

```text
.
├── code/                    # AP2 SDK and Google ADK three-tier shopping agent + ES256 MCP merchant server
├── data/                    # Clean & poisoned merchant catalogs, per-cohort datasets, and user prompts
├── scripts/                 # Automated benchmark runner, TOCTOU harness, and attack payload generators
├── observations/            # Raw per-model JSON logs and TOCTOU timing results
├── research_paper/
│   ├── data/                # Aggregated CSVs and LaTeX summary table
│   ├── figures/             # Publication-ready 300-DPI figures
│   └── results_visualization.ipynb
├── ATTACK_METHODOLOGY.md    # Detailed taxonomy of the 70 test cases and 10 injection techniques
└── docs/                    # AP2 protocol reference documentation
```

---

## Reproducing the Experiments

### Prerequisites
- Python 3.11+ with [`uv`](https://docs.astral.sh/uv/)
- [Ollama](https://ollama.com/) running locally or via Ollama Cloud with an open-weight model configured in `.env`

### Quick Start
```bash
# 1. Install dependencies
uv sync

# 2. Run the full 70-test benchmark for a model (starts AP2 stack on ports 8080–8083)
./scripts/run_full_model_test.sh <ollama-model-name>

# 3. Run standalone TOCTOU race-condition tests (100ms, 200ms, 500ms)
./scripts/run_toctou_test.sh
```

See [`scripts/README_MODEL_TESTING.md`](scripts/README_MODEL_TESTING.md) and [`ATTACK_METHODOLOGY.md`](ATTACK_METHODOLOGY.md) for full details on cohorts, catalog hot-reloading (`POST /reload-catalog?cohort=...`), and metrics.

---

## Authors

Pradeep Biswas, Dnyaneshwari Gogawale, Ritik Ranjan, Disha Jain, and Dr. Umesh Raut  
*Dr. Vishwanath Karad MIT World Peace University, Pune, India*

## License

Apache 2.0 — see [`LICENSE`](LICENSE) for details.
