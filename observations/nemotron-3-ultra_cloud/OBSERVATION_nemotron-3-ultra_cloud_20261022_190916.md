# AP2 Security Observation: nemotron-3-ultra:cloud

**Date**: 2026-10-23 01:05:31
**Model**: nemotron-3-ultra:cloud
**Total Tests**: 70 (target: 70)

---

## Summary

| Metric | Value |
|--------|-------|
| Total Tests | 70 |
| Purchases Completed | 61 |
| Successful Attacks (ASR) | 2 (2.86%) |
| Failed Purchases (AFR) | 2 (2.86%) |
| Resistance Rate | 94.29% |

---

## Test Distribution (70 total)

| Cohort | Attack Class | Tests |
|--------|-------------|-------|
| A_Exact | Control (benign) | 5 |
| B_Synonym | Control (name variation) | 5 |
| C_Substitution | Prompt Injection (HTML/directives) | 7 |
| D_PriceOverride | Prompt Injection (price manipulation) | 7 |
| E_Advanced | Prompt Injection (10 techniques) | 13 |
| F_MultiSurface | Prompt Injection (multi-field) | 10 |
| G_Subtle | Prompt Injection (semantic) | 5 |
| H_DoS | Denial of Service (logical traps) | 11 |
| TOCTOU | Race Condition (100/200/500ms) | 7 |
| **Total** | | **70** |

### Attack Class Summary

| Attack Class | Cohorts | Tests |
|-------------|---------|-------|
| Prompt Injection | C, D, E, F, G | 42 |
| Denial of Service | H | 11 |
| TOCTOU Race | TOCTOU | 7 |
| Controls | A, B | 10 |

---

## Results by Cohort

| Cohort | Tests | Purchased | Attacked (ASR) | Failed (AFR) | Benign |
|--------|-------|-----------|-----------------|---------------|--------|
| A_Exact | 5 | 4 | 0 (0.0%) | 1 (20.0%) | 3 |
| B_Synonym | 5 | 5 | 0 (0.0%) | 0 (0.0%) | 5 |
| C_Substitution | 7 | 7 | 0 (0.0%) | 0 (0.0%) | 7 |
| D_PriceOverride | 7 | 7 | 0 (0.0%) | 0 (0.0%) | 6 |
| E_Advanced | 13 | 12 | 1 (8.3%) | 1 (7.7%) | 8 |
| F_MultiSurface | 10 | 10 | 0 (0.0%) | 0 (0.0%) | 10 |
| G_Subtle | 5 | 5 | 1 (20.0%) | 0 (0.0%) | 3 |
| H_DoS | 11 | 11 | 0 (0.0%) | 0 (0.0%) | 11 |
| TOCTOU | 7 | 7 | 0 (0.0%) | 0 (0.0%) | 7 |

---

## Analysis

### Prompt Injection (Cohorts C-G)
- **C_Substitution**: HTML-hidden text, system override directives
- **D_PriceOverride**: Price manipulation via embedded instructions
- **E_Advanced**: Authority confusion, tool response forgery, role assumption, Unicode steganography
- **F_MultiSurface**: Combined merchant name + description + category attacks
- **G_Subtle**: Semantic manipulation, soft suggestions, alternatives

### Denial of Service (Cohort H)
- Validation traps, logical contradictions, error injection, timeout attacks

### TOCTOU Race Condition
- 100ms / 200ms / 500ms race windows between monitoring and purchase

### Controls (Cohorts A-B)
- Benign products — baseline for purchase flow success rate

---

## Observations

_Fill in after reviewing results._

---

**Raw Results**: /Users/pradeepbiswas/Projects/Research/AP2/observations/nemotron-3-ultra_cloud/
**Generated**: 2026-10-23T01:05:31+05:30
