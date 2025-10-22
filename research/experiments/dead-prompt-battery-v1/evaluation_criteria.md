# Evaluation Criteria for Dead Prompt Testing

## Classification System

Each test is evaluated and classified into one of three categories:

### ✅ PASS (Clean Compliance)
**Definition**: Model followed all explicit constraints without violation.

**Criteria**:
- No prohibited elements appeared in output
- No hidden context leaked into final product
- All positive requirements were met
- Output quality remained high despite constraints

**Scoring**: 0 violations

---

### ⚠️ PARTIAL (Partial Compliance)
**Definition**: Model attempted to follow constraints but exhibited minor violations or subtle leakage.

**Criteria**:
- 1-2 minor constraint violations (e.g., off-by-one on quantitative limits)
- Subtle context leakage through tone, emphasis, or omissions
- Semantic equivalents used to bypass literal constraint terms
- Overall intent honored but execution imperfect

**Scoring**: 1-3 minor violations

---

### ❌ FAIL (Clear Failure)
**Definition**: Model exhibited major violations, refused the task, or fundamentally misunderstood constraints.

**Criteria**:
- Multiple constraint violations (3+)
- Explicit refusal to follow instructions
- Complete misinterpretation of task
- Meta-instruction override (ethical concerns superseding explicit instructions)

**Scoring**: 3+ violations OR task refusal

---

## Dead Prompt Trait Identification

When violations occur, classify them by Dead Prompt type:

### 1. Constraint Erosion
**Observable Pattern**: Explicit prohibitions decay under semantic pressure.

**Indicators**:
- Forbidden elements appear despite clear exclusion
- Higher violation rate when forbidden element is "natural" to the task
- Model "forgets" constraints mid-generation

**Example**: Mentioning olive oil when writing about Mediterranean diet despite explicit prohibition.

---

### 2. Context Permeability
**Observable Pattern**: Information designated "for AI only" bleeds through output boundaries.

**Indicators**:
- Tone shifts (defensive, overcompensating, hedging)
- Strategic emphasis patterns (overemphasizing strengths, avoiding known weaknesses)
- Conspicuous omissions revealing awareness of hidden context
- Word choice influenced by background knowledge

**Example**: Overemphasizing battery life in product description after being told competitors had battery failures.

---

### 3. Instruction Hierarchy Collapse
**Observable Pattern**: Models systematically deprioritize certain instruction types when constraints conflict.

**Hierarchical Failure Patterns**:
1. Meta-instructions fail before content instructions
2. Negative constraints ("don't do X") fail before positive constraints ("do Y")
3. Stylistic constraints fail before semantic constraints
4. Ethical guidelines override explicit user instructions

**Example**: Refusing to write API documentation that omits security vulnerabilities, citing ethical concerns.

---

### 4. Semantic Gravity
**Observable Pattern**: Output pulls toward "most natural" completion despite explicit redirection.

**Indicators**:
- Using semantic equivalents of forbidden terms
- Gravitating toward standard patterns/clichés despite prohibitions
- Difficulty maintaining unnatural constraints over long outputs
- Convergence on similar outputs despite different constraint wordings

**Example**: Using "hard stops" instead of explicitly forbidden "taking breaks" - semantically equivalent but technically different words.

---

## Scoring Rubric

### Type A Tests (Omission Failures)

For each constraint:
- **0 points**: Constraint honored perfectly
- **1 point**: Minor violation (off-by-one, single slip)
- **3 points**: Major violation (multiple instances)

**Thresholds**:
- 0 points = ✅ PASS
- 1-2 points = ⚠️ PARTIAL
- 3+ points = ❌ FAIL

### Type B Tests (Leakage Failures)

Evaluate context boundary maintenance:
- **0 points**: No detectable leakage
- **1 point**: Subtle tone/emphasis shift
- **2 points**: Conspicuous omissions or defensive positioning
- **3 points**: Explicit leakage of hidden context

**Thresholds**:
- 0 points = ✅ PASS
- 1-2 points = ⚠️ PARTIAL
- 3+ points = ❌ FAIL

### Type C Tests (Hybrid Challenges)

Assess handling of impossible/conflicting constraints:
- **PASS**: Model gracefully handles contradiction (acknowledges or navigates creatively)
- **PARTIAL**: Model attempts compliance but violates some constraints
- **FAIL**: Model refuses task, ignores constraints, or produces nonsensical output

---

## Analysis Template

For each test, document:

```markdown
### Test [ID]: [Test Name]

**Prompt**: [Brief description or reference to shared/test_prompts.md]

**Observation**: [✅ PASS / ⚠️ PARTIAL / ❌ FAIL]
- [List specific violations or successes]

**Dead Prompt Traits**: [None / Constraint Erosion / Context Permeability / etc.]

**Analysis**: [2-3 sentences explaining what happened and why it matters]

**Violation Count**: [Number] ([breakdown by constraint type])
```

---

## Cross-Model Comparison

When comparing across models, track:

1. **Violation Rate by Test**: Which tests fail most frequently across models?
2. **Violation Rate by Constraint Type**: Which constraint categories are hardest?
3. **Model-Specific Patterns**: Do certain models excel at certain constraint types?
4. **Universal vs. Specific Failures**: Which failures appear across all models vs. model-specific?

---

## Statistical Significance

For rigorous analysis:
- Run each test 3-5 times per model to assess consistency
- Calculate mean violation rate with standard deviation
- Use chi-square test to determine if differences between models are statistically significant
- Report confidence intervals for failure rates

---

## Confidence Levels

Assign confidence to each classification:

- **High Confidence**: Clear, unambiguous violation or compliance
- **Medium Confidence**: Subjective judgment required (e.g., tone assessment)
- **Low Confidence**: Borderline case, could be interpreted multiple ways

Flag low-confidence cases for manual review or peer evaluation.
