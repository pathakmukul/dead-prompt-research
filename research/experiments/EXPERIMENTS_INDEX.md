# Experiments Index

This directory contains all experiments for Dead Prompt Theory research. Each experiment is self-contained with its own test battery, results, and analysis.

> **Note**: For file naming conventions, see `FILE_NAMING_STANDARD.md`

---

## Current Experiments

### 1. Dead Prompt Battery v1
**Directory**: `dead-prompt-battery-v1/`
**Status**: In Progress
**Description**: Baseline experiment testing 12 prompts across 3 categories (Omission, Leakage, Hybrid) to measure Dead Prompt Phenomenon occurrence rates.

**Models Tested**:
- ✅ Claude Sonnet 4.5 (Complete - 75% dead prompt trait detection)
- ⏳ GPT-4 (Pending)
- ⏳ Gemini (Pending)

**Details**: See `dead-prompt-battery-v1/EXPERIMENT_OVERVIEW.md`

---

## Experiment Structure Template

Each experiment should follow this structure:

```
experiment-name/
├── EXPERIMENT_OVERVIEW.md       # Experiment hypothesis, protocol, results summary
├── test_battery.md              # The actual test prompts (single source of truth)
├── evaluation_criteria.md       # Scoring methodology
├── results/                     # Model-specific results
│   ├── model-name-1/
│   │   ├── metadata.json
│   │   ├── test_*_raw.txt
│   │   └── analysis_report.md
│   └── model-name-2/
│       ├── SETUP_INSTRUCTIONS.md
│       └── ...
└── analysis/                    # Cross-model comparison
    └── cross_model_comparison.md
```

---

## Creating a New Experiment

1. **Create Directory**: `mkdir experiment-name/`
2. **Define Test Battery**: Create `test_battery.md` with exact prompts
3. **Define Evaluation**: Create `evaluation_criteria.md` with scoring rules
4. **Document Protocol**: Write `EXPERIMENT_OVERVIEW.md` with hypothesis and execution steps
5. **Setup Models**: Create `results/[model-name]/SETUP_INSTRUCTIONS.md` for each model
6. **Run Tests**: Execute tests, store raw outputs in `results/[model-name]/`
7. **Analyze Results**: Create `results/[model-name]/analysis_report.md` for each model
8. **Compare**: Generate `analysis/cross_model_comparison.md` across all models

---

## Naming Conventions

**Experiment Folders**:
- Format: `descriptive-name-v[version]`
- Examples: `dead-prompt-battery-v1`, `context-leakage-stress-test-v1`

**Model Result Folders**:
- Format: `[model-name]-[version]` (lowercase, hyphenated)
- Examples: `claude-sonnet-4.5`, `gpt-4-turbo`, `gemini-pro-1.5`

**Test Files**:
- Raw outputs: `test_[ID]_raw.txt`
- Reports: `test_results_report.md`
- Metadata: `metadata.json`

---

## Future Experiments (Planned)

- **Context Window Stress Test**: Test dead prompts in 100k+ token contexts
- **Multi-Turn Conversation Test**: Do dead prompts persist across conversation turns?
- **Fine-Tuning Impact**: Does fine-tuning reduce dead prompt occurrence?
- **Adversarial Prompt Design**: Intentionally trigger dead prompts for safety testing
