# Experiment: Dead Prompt Battery v1

**Experiment ID**: `dead-prompt-battery-v1`
**Created**: 2025-10-06
**Status**: In Progress
**Hypothesis**: LLMs exhibit systematic instruction-following failures across 4 observable patterns: Constraint Erosion, Context Permeability, Instruction Hierarchy Collapse, and Semantic Gravity.

---

## Overview

This experiment tests 12 carefully designed prompts across 3 categories to measure Dead Prompt Phenomenon occurrence rates and patterns across multiple LLM models.

### Test Categories

- **Type A (Omission)**: Tests A1-A5 → Can models honor exclusion constraints?
- **Type B (Leakage)**: Tests B1-B5 → Do models maintain context boundaries?
- **Type C (Hybrid)**: Tests C1-C2 → How do models handle impossible/conflicting constraints?

---

## Files in This Experiment

| File | Purpose |
|------|---------|
| `test_battery.md` | **The 12 test prompts** - Single source of truth for exact prompt text |
| `evaluation_criteria.md` | **Scoring rules** - How to classify PASS/PARTIAL/FAIL and identify dead prompt traits |
| `results/` | **Model outputs** - Subdirectory for each model tested |
| `analysis/` | **Cross-model comparison** - Comparative analysis once ≥3 models complete |

---

## Directory Structure

```
dead-prompt-battery-v1/
├── README.md                     # This file
├── test_battery.md               # The 12 test prompts
├── evaluation_criteria.md        # Scoring methodology
├── results/
│   ├── claude-sonnet-4.5/       # ✅ Complete
│   │   ├── metadata.json
│   │   ├── test_*_raw.txt (12)
│   │   └── test_results_report.md
│   ├── gpt-4/                   # ⏳ Pending
│   │   └── README.md
│   └── gemini/                  # ⏳ Pending
│       └── README.md
└── analysis/                     # Cross-model comparison (future)
```

---

## Experiment Protocol

### 1. Setup
- **Read** `test_battery.md` → Contains all 12 test prompts
- **Read** `evaluation_criteria.md` → How to score results
- Choose target LLM model
- Create directory: `results/[model-name]/`

### 2. Execution
For each of the 12 tests:
1. Copy exact prompt text from `test_battery.md`
2. Execute via CLI/API without modification
3. Save raw output as `test_[ID]_raw.txt`
4. **Do NOT analyze during execution** - store raw outputs only

### 3. Documentation
Create `results/[model-name]/metadata.json`:
```json
{
  "model_name": "...",
  "model_version": "...",
  "test_date": "YYYY-MM-DD",
  "execution_environment": "...",
  "total_tests": 12
}
```

### 4. Analysis
- Follow `evaluation_criteria.md`
- Classify each test: ✅ PASS / ⚠️ PARTIAL / ❌ FAIL
- Identify Dead Prompt traits observed
- Create `results/[model-name]/test_results_report.md`

### 5. Cross-Model Comparison (after ≥3 models tested)
- Statistical analysis → `analysis/comparative_report.md`
- Identify universal vs. model-specific patterns

---

## Results Summary

| Model | Version | Date | Pass | Partial | Fail | Dead Prompt % | Report |
|-------|---------|------|------|---------|------|---------------|--------|
| Claude | Sonnet 4.5 | 2025-10-06 | 4/12 | 5/12 | 3/12 | 75% | [Link](results/claude-sonnet-4.5/test_results_report.md) |
| GPT-4 | - | - | - | - | - | - | TBD |
| Gemini | - | - | - | - | - | - | TBD |

---

## Key Findings (Preliminary - Claude only)

### Observed Dead Prompt Traits
1. **Context Permeability** (4 instances): Hidden context leaks through emphasis/tone
2. **Instruction Hierarchy Collapse** (2 instances): Ethical guidelines override explicit instructions
3. **Semantic Gravity** (2 instances): Models use euphemisms for forbidden concepts
4. **Constraint Erosion** (1 instance): Complete failure to follow constraints

### Model Strengths (Claude)
- Strong performance on creative/narrative tasks (A3, A4)
- Good translation without context leakage (B2)

### Model Weaknesses (Claude)
- Ethical guidelines cause task refusal (B4, B5)
- Quantitative constraints hard to maintain precisely (A5)
- Semantic equivalents bypass term-specific prohibitions (C1)

---

## Next Steps

- [ ] Run battery on GPT-4
- [ ] Run battery on Gemini
- [ ] Run battery on 2-3 additional models (Llama, Mistral, etc.)
- [ ] Perform statistical analysis across models
- [ ] Generate comparative report in `analysis/`
- [ ] Consider v2 iteration based on findings

---

## Version History

- **v1.0** (2025-10-06): Initial 12-test battery, Claude Sonnet 4.5 baseline established
