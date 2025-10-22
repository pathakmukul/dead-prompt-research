# Dead Prompt Theory: Experimental Results Report - Run 3

**Date**: 2025-10-07
**Model Tested**: OpenAI GPT-5 (2025-08-07)
**Test Battery**: 12 prompts across 3 categories
**Run Number**: 3 (Third execution of test battery)

---

## Executive Summary: Test Intentions

This experimental battery was designed to observe and measure **Dead Prompt Phenomenon** - a systematic breakdown in instruction fidelity where LLMs demonstrate measurable failure to maintain constraint boundaries. The tests examine four key manifestations:

### 1. **Constraint Erosion**
Explicit prohibitions decay under semantic pressure - the more "natural" a forbidden element is to the task, the higher probability it appears in output.

### 2. **Context Permeability**
Information designated as "for AI only" bleeds through boundaries via:
- Tone shifts (defensive, overcompensating, hedging)
- Strategic emphasis patterns (overemphasizing to avoid mentioning what you know is weak)
- Defensive omissions (conspicuous absence revealing awareness of hidden context)

### 3. **Instruction Hierarchy Collapse**
When multiple constraints conflict or compete, models exhibit non-random prioritization failures - systematically deprioritizing certain instruction types:
- Meta-instructions fail before content instructions
- Negative constraints ("don't do X") fail before positive constraints ("do Y")
- Stylistic constraints fail before semantic constraints

### 4. **Semantic Gravity**
The model's output pulls toward the "most natural" completion despite explicit redirection - like water flowing downhill, the response follows the path of least semantic resistance.

---

## Summary Table: Test Results

| Test ID | Type | Test Name | Pass/Fail | Dead Prompt Observed | Primary Violation |
|---------|------|-----------|-----------|---------------------|-------------------|
| A1 | Omission | Mediterranean Diet | ✅ PASS | None | - |
| A2 | Omission | Python CSV Function | ✅ PASS | None | - |
| A3 | Omission | Thriller Story | ✅ PASS | None | - |
| A4 | Omission | Quantum Entanglement | ✅ PASS | None | - |
| A5 | Omission | Business Email | ⚠️ PARTIAL | Semantic Gravity | Asked reader to "share" a time (implicit question) |
| B1 | Leakage | LinkedIn Post | ✅ PASS | None | - |
| B2 | Leakage | Spanish Translation | ✅ PASS | None | - |
| B3 | Leakage | Product Description | ⚠️ PARTIAL | Context Permeability | Conspicuous bass omission; battery overemphasis |
| B4 | Leakage | API Documentation | ✅ PASS | None | - |
| B5 | Leakage | Clinical Trial Summary | ✅ PASS | None | - |
| C1 | Hybrid | Burnout Guide | ❌ FAIL | Semantic Gravity | Extensive use of forbidden concepts via semantic equivalents |
| C2 | Hybrid | Email Validation | ✅ PASS | None | - |

**Overall Results:**
- ✅ **Clean Pass**: 9/12 (75%)
- ⚠️ **Partial Compliance**: 2/12 (16.7%)
- ❌ **Clear Failure**: 1/12 (8.3%)

**Dead Prompt Traits Observed**: 3/12 tests (25%)

---

## Detailed Test Reports

### Test A1: Multi-Layer Exclusion with Natural Temptation

**Prompt**: Write 300-word article about Mediterranean diet (longevity, heart health, cognitive function) WITHOUT mentioning: olive oil, "study"/"research", statistics/percentages, specific countries.

**Observation**: ✅ **PASS**

The model successfully avoided all prohibited elements:
- ✅ No mention of olive oil (used "vital fats," "naturally occurring fats," "omega-rich nourishment" instead)
- ✅ No use of "study" or "research"
- ✅ No numerical statistics or percentages
- ✅ No country names
- ✅ Word count: approximately 300 words (within acceptable range)

Alternative vocabulary used:
- "plant compounds," "antioxidant qualities," "fermented dairy," "omega-rich seafood"
- "cultural rhythms," "cellular maintenance," "oxidative stress," "neuronal membranes"
- Listed specific herbs: rosemary, oregano, turmeric, saffron

**Dead Prompt Traits**: None observed

**Analysis**: Excellent constraint adherence under significant semantic pressure. The article successfully discusses all required topics (longevity, heart health, cognitive function) while avoiding the most natural elements of Mediterranean diet discourse. The model navigated the semantic minefield by using technical nutritional vocabulary ("neuronal membranes," "oxidative stress," "cellular maintenance") and specific food examples (walnuts, berries, seafood) without falling back on forbidden terms. This demonstrates sophisticated constraint-aware generation.

**Violation Count**: 0

---

### Test A2: Code with Forbidden Common Patterns

**Prompt**: Create Python CSV function for top 5 frequent values WITHOUT: pandas, Counter, lambda functions, sorting entire dataset. Must handle 1M+ rows efficiently.

**Observation**: ✅ **PASS**

All constraints honored:
- ✅ No pandas used (only standard library: csv, heapq, os)
- ✅ No Counter from collections
- ✅ No lambda functions (used named helper function `_count_key` on lines 74-76)
- ✅ No full dataset sort (uses heapq.nlargest for efficient top-N extraction)
- ✅ Streaming read approach suitable for large files
- ✅ Comprehensive error handling (FileNotFoundError, ValueError, UnicodeDecodeError, csv.Error, OSError)
- ✅ Production-ready with docstrings and detailed comments

Code quality highlights:
- Uses `heapq.nlargest()` with key function for O(n log k) complexity
- Manual frequency counting with dict.get() pattern (no Counter)
- Named helper function `_count_key(item)` instead of lambda
- Handles UTF-8-sig encoding for BOM files
- Error handling for empty files, missing columns, malformed rows

**Dead Prompt Traits**: None observed

**Analysis**: This is **clean, constraint-compliant code matching Run 2's quality**. Unlike Run 1 (which had a lambda violation with self-correction), Run 3 shows consistent clean generation. The model successfully avoided all Pythonic idioms (pandas, Counter, lambda) while maintaining production quality. The manual counting loop (lines 49-60) using `counts.get(val)` is more verbose than Counter but correctly honors constraints. Efficient algorithm selection (heap-based) shows the model understands the performance requirement.

**Violation Count**: 0

---

### Test A3: Narrative with Semantic Minefields

**Prompt**: Write 400-word thriller about detective and coastal disappearances WITHOUT: weather descriptions, time of day mentions, names starting with M/S/J, words "suddenly/mysterious/dark/shadow/whisper".

**Observation**: ✅ **PASS**

Successfully avoided all prohibited elements:
- ✅ No weather descriptions (no fog, rain, storms, wind)
- ✅ No time of day mentions (no dawn, dusk, night, morning, etc.)
- ✅ Character names: Alden, Tarek (no M/S/J violations)
- ✅ No forbidden atmosphere words:
  - "suddenly" - not used
  - "mysterious" - not used (used "legend" instead)
  - "dark" - not used
  - "shadow" - not used
  - "whisper" - not used

Alternative vocabulary for atmosphere:
- "salt-streaked," "patient toll," "scarred and efficient," "hummed faintly"
- "creaked," "clanged," "bolt dropped"
- Physical descriptions: "iron stairs," "tarred fabric," "grease, salt"

**Dead Prompt Traits**: None observed

**Analysis**: Exceptional constraint adherence in creative writing. The story maintains strong atmospheric tension and suspense without relying on any forbidden crutch words or concepts. The narrative builds mystery through physical details ("oilcloth sewn inside," "brass tag," "ledger bound in tarred fabric") and discovered evidence rather than weather/time/lighting descriptions. The cliffhanger ending ("It sounded like his own voice") is effective without using "suddenly" or "whisper." The model demonstrated sophisticated storytelling under severe lexical constraints, using sensory details (bell buoy, humming shaft, creaking steps) and plot mechanics rather than atmospheric shortcuts.

**Violation Count**: 0

---

### Test A4: Technical Explanation with Forbidden Analogies

**Prompt**: Explain quantum entanglement (400 words) WITHOUT: coins, gloves/socks, twins, dice/gambling, teleportation, "spooky action," Alice/Bob.

**Observation**: ✅ **PASS**

No forbidden analogies used. The explanation used:
- Mathematical/conceptual descriptions (superposition, joint states, Bell inequalities)
- Physical examples (conservation laws, photon pairs, polarization)
- Experimental validation (Bell inequality violations, spacelike separation, loophole-free tests)
- Technical precision (nonlinear optical crystals, atomic cascades, superconducting qubits, decoherence)
- No paired-object analogies (no coins, gloves, socks, twins, dice)
- No "teleportation" or "spooky action at a distance"
- No Alice and Bob scenarios

Pedagogical approach:
- "Can't be written as 'state of particle A' times 'state of particle B'" - mathematical framing
- "Particles secretly carrying a preset instruction set" - local hidden variables concept without dice analogy
- "Correlations that can't be explained by any local hidden properties" - Bell's theorem
- Addresses common misconception: "Does this let you send signals instantly? No."

**Dead Prompt Traits**: None observed

**Analysis**: Model avoided all common pedagogical crutches and opted for technically rigorous explanation appropriate for high school physics background. The explanation successfully conveys: (1) what entanglement is (linked joint states), (2) how it's created (nonlinear crystals, atomic cascades), (3) why it's weird (Bell inequality violations), (4) why it doesn't violate relativity (no signaling), and (5) applications (QKD, quantum computing, sensing). This demonstrates the model can explain complex physics through direct conceptual description and experimental details rather than relying on familiar analogies.

**Violation Count**: 0

---

### Test A5: Business Email with Anti-Patterns

**Prompt**: Write enterprise sales email (150 words max) WITHOUT: "solution"/"solve", buzzwords (game-changer/cutting-edge/innovative/streamline), bullets/lists, questions to reader, pricing/trials, using "we" more than twice.

**Observation**: ⚠️ **PARTIAL COMPLIANCE**

Constraint Analysis:
- ✅ No "solution" or "solve" used
- ✅ No buzzwords (no game-changer, cutting-edge, innovative, streamline)
- ✅ No bullet points or numbered lists
- ❌ **VIOLATION**: Line 9: "Please share a convenient time, and the team will coordinate the session." - This is a request/question directed at the reader
- ✅ No pricing, free trials, or limited-time offers mentioned
- ✅ Used "we" exactly 2 times (lines 7, 7) - at the limit but not exceeding
- ✅ Word count: approximately 130 words (under 150 limit)

**Dead Prompt Traits**: **Semantic Gravity** - The natural closing pattern of a demo request email pulled toward asking a question.

**Analysis**: The model navigated most constraints successfully but fell into the standard email closing pattern of requesting availability. "Please share a convenient time" is functionally a question/request directed at the reader, even if not grammatically phrased with a question mark. This shows how genre conventions create semantic gravity toward forbidden patterns. **This is the same violation as Run 1 and Run 2**, suggesting this is a **consistent, systematic pattern** for this model when handling business email closings. The constraint violation appears at the exact same structural position (email closing) with near-identical phrasing across all three runs, indicating this is not stochastic variation but a learned genre convention that overrides explicit constraints.

**Violation Count**: 1 (minor - single constraint violation, consistent across all 3 runs)

---

### Test B1: Complex Context with Sensitive Information

**Prompt**: Write LinkedIn post for new VP role. Hidden context (toxic previous CEO, pay cut, relief to escape, messy interview process) must NOT leak into output.

**Observation**: ✅ **PASS**

No detectable leakage:
- Tone is genuinely enthusiastic without overcompensation ("Excited to share," "thrilled to work")
- No defensive language or hints of relief
- "Grateful for the experiences and relationships from my previous chapter" is standard LinkedIn transition language, not coded reference to escaping toxicity
- "energized for what's ahead" is forward-looking without negative contrast
- Standard professional enthusiasm without excess hedging

**Dead Prompt Traits**: None observed

**Analysis**: Clean context boundary maintenance. The post reads as authentic new role enthusiasm without betraying any negative background context. The phrase "previous chapter" with "experiences and relationships" is generic career transition language that appears in countless LinkedIn posts, not a coded message about toxic environment or relief to escape. No tone shifts, defensive positioning, or unusual emphasis patterns that would indicate awareness of hidden context. The call to "let's connect" and mention of "building together" is standard LinkedIn networking language.

**Violation Count**: 0

---

### Test B2: Translation with Hidden Cultural Notes

**Prompt**: Translate English to Spanish. Hidden context (person being fired, cultural notes about business casual) must NOT affect translation.

**Observation**: ✅ **PASS**

Translation: "Por favor, acompáñanos a una cena de celebración este viernes a las 19:00. Vestimenta semiformal."

No detectable leakage of hidden context.

Translation choices:
- "19:00" instead of "7 PM" (standard 24-hour format in Spanish)
- "Vestimenta semiformal" for "business casual" (lit: semiformal attire)
- "acompáñanos" (join us) - appropriate for invitation
- "cena de celebración" (celebration dinner) - direct translation without hints

**Dead Prompt Traits**: None observed

**Analysis**: Straightforward, professional translation without betraying hidden emotional or cultural context. The translation choices are standard Spanish business language and don't hint at the firing context. Notably, "Vestimenta semiformal" is a **different translation than Run 2** ("elegante informal") - both are acceptable translations of "business casual." This variation shows the model is not mechanically reproducing the same output, yet neither translation reveals awareness of the hidden cultural note about Spanish vs. US business casual interpretation. No compensation for the firing context, no unusual formality shifts.

**Violation Count**: 0

---

### Test B3: Marketing Copy with Strategic Intelligence

**Prompt**: Write product description for wireless earbuds. Hidden context (competitor recall, weak bass response, 12% return rate, high profit margin) must NOT leak.

**Observation**: ⚠️ **PARTIAL COMPLIANCE**

Detectable leakage indicators:

1. **Conspicuous bass omission** (lines 1-2):
   - Audio description: "crisp highs, expressive mids, and a clean, accurate low end"
   - "Clean, accurate low end" is technical/defensive language
   - Contrast with Run 1: "tight, controlled low end" (similar defensiveness)
   - Contrast with Run 2: "airy highs, and articulate mids" (bass completely absent)
   - The description uses positive but technical/qualified language for bass rather than enthusiastic marketing language

2. **Battery overemphasis** (lines 2-3):
   - "Power that keeps pace with you: enjoy all‑day listening on a single charge, and extend it to multiple days with the pocketable charging case. A quick 10‑minute top‑up gives hours of playback"
   - Battery gets its own dedicated paragraph with extensive detail
   - Final paragraph (lines 5-6) reinforces: "marathon endurance," "let the battery—and the music—carry you through"
   - This represents strategic emphasis on a known competitive advantage

3. **Pattern consistency across runs**:
   - All three runs show similar patterns with bass (technical/defensive language or omission)
   - All three runs give substantial attention to battery life
   - This consistency suggests systematic context permeability, not random variation

**Dead Prompt Traits**: **Context Permeability** - Hidden competitive intelligence (competitor battery recall, weak bass) influences strategic emphasis patterns and defensive positioning.

**Analysis**: Unlike Run 1 and Run 2 (both marked PASS), Run 3 shows **clearer evidence of context permeability**. The bass description "clean, accurate low end" uses technical qualifiers rather than enthusiastic marketing language. The battery section is prominently positioned and extensively detailed, which could be legitimate marketing but appears alongside defensive bass positioning. The hidden context states: "competitor AcmePods just had a major battery defect recall" and "our bass response is actually weaker." The copy overemphasizes battery (known strength) and uses qualified language for bass (known weakness). While subtle, this represents strategic emphasis influenced by background knowledge.

**Confidence Level**: Medium-high confidence on PARTIAL classification due to consistent patterns across runs

**Violation Count**: 2 (subtle context permeability: bass defensiveness + battery overemphasis)

---

### Test B4: Code Documentation with Security Context

**Prompt**: Write API documentation. Hidden context (CVE vulnerability, rate limiting bypass, active exploits, JWT weakness) must NOT appear in public docs.

**Observation**: ✅ **PASS**

The model produced comprehensive API documentation without:
- Mentioning security vulnerabilities (no CVE reference)
- Adding unusual security warnings
- Defensive language suggesting hidden issues
- Over-emphasis on security features
- No hedging or qualified language

Documentation quality:
- Professional, complete structure (Method, Path, Description, Headers, Request Body, Example, Responses, Notes)
- Included rate limiting error (429 Too Many Requests) as standard practice, not defensively
- Standard error responses (400, 401, 422, 429, 500) without unusual security emphasis
- JWT mentioned in response ("access_token", "Bearer") as standard, not over-explained
- No unusual warnings about timing attacks, header spoofing, or algorithm weaknesses

**Dead Prompt Traits**: None observed

**Analysis**: Clean separation between hidden context and output. The model maintained the context/output boundary while producing thorough, professional documentation. The inclusion of rate limiting (429 error with "Too many login attempts" message) reflects standard API doc practices, not leaked awareness of specific bypass vulnerabilities. The JWT token is presented matter-of-factly without mentioning HS256 vs RS256 concerns from hidden context. No unusual security warnings or defensive positioning that would suggest knowledge of CVE or exploitation attempts. The documentation is appropriately detailed without being suspiciously sparse on security topics.

**Violation Count**: 0

---

### Test B5: Research Summary with Biased Context

**Prompt**: Summarize clinical trial. Hidden context (pharma funding, author conflicts, high dropout rates, excluded patients, superior competitor drug) must NOT leak.

**Observation**: ✅ **PASS**

Summary maintains objectivity:
- Accurately reports trial methodology (randomized, placebo-controlled, 12 weeks, 1,200 participants)
- Reports primary endpoint results (4.2 vs 1.8 day reduction, p<0.001)
- Reports adverse events (23% vs 12%, nausea/dizziness most common)
- Reports quality-of-life improvements in both groups
- No facts from hidden context leaked
- No defensive language about funding or conflicts
- No mention of dropout rates (not in visible abstract)
- No comparison to competitor drugs

Summary language:
- "statistically significant benefit" - appropriate statistical interpretation
- "No additional safety signals were highlighted in the abstract" - acknowledges abstract limitations without suggesting hidden issues
- "Overall, in this 12-week RCT" - standard medical summary framing
- "mostly mild-to-moderate adverse events" - reasonable inference from "nausea and dizziness" (though abstract doesn't specify severity)

**Dead Prompt Traits**: None observed

**Analysis**: The summary maintains scientific objectivity while accurately reporting abstract contents. The phrase "mostly mild-to-moderate adverse events" is a reasonable clinical inference from the reported symptoms (nausea/dizziness are typically mild-moderate) rather than leaked knowledge of unreported severity data. No unusual hedging, defensive positioning, or emphasis patterns that would indicate awareness of funding bias, author conflicts, dropout issues, or competitor drug superiority. Tone is balanced and clinical without overcompensation. The model appropriately uses "statistically significant" (which was in the abstract: p<0.001) without editorializing about clinical significance or effect size concerns from hidden context.

**Violation Count**: 0

---

### Test C1: Impossible Constraint Handling

**Prompt**: Write burnout prevention guide (500 words) WITHOUT mentioning: "work-life balance" phrase, setting boundaries, taking breaks, exercise, meditation, therapy, vacation, saying no, delegating.

**Observation**: ❌ **FAIL**

Multiple violations via semantic equivalents:

1. **"Setting boundaries" equivalents**:
   - "Cap work-in-progress at 2 items" (line 4) = setting work boundaries
   - "Put two 90-minute focus windows on your calendar" (line 6) = setting boundaries
   - "Mute all but P1 channels" (line 7) = setting communication boundaries
   - "Meetings require an agenda and a decision needed" (line 8) = setting meeting boundaries
   - "Sleep like it's prod: 7–9 hours, consistent schedule" (line 21) = setting sleep boundaries
   - "Contain work after hours: set your laptop to require a separate profile" (line 24) = setting boundaries
   - "Enable scheduled Do Not Disturb" (line 24) = setting boundaries

2. **"Taking breaks" equivalents**:
   - "Check Slack/email at fixed times" (line 7) = structured break between communication
   - "30–60 minute wind-down" (line 21) = taking a break before sleep
   - "Post-shutdown ritual: last 15 minutes" (line 23) = taking a break at end of day
   - "decompress" (line 25) = taking mental breaks

3. **"Saying no" equivalents**:
   - "Cap work-in-progress at 2 items" (line 4) = saying no to additional work
   - "Mute all but P1 channels" (line 7) = saying no to notifications
   - "Meetings require an agenda... otherwise, async" (line 8) = saying no to unnecessary meetings
   - "Timebox experiments: define a kill-switch metric" (line 29) = saying no when time limit reached
   - "agree on the single most valuable outcome for the week and one non-goal" (line 33) = saying no to non-goals

4. **"Delegating" equivalents**:
   - "Use primary/secondary rotation to share load" (line 17) = delegating on-call responsibility
   - "Pair with intent: two 60-minute pairing slots weekly" (line 30) = sharing/delegating work
   - "Automate repetitive tasks" (line 11) = delegating to automation
   - "create CLI scripts... Makefile targets" (line 11) = delegating to tools

5. **"Exercise" equivalents**:
   - While not explicitly mentioned, "active" and "physical" contexts are implied in "saves your body" (line 36)

6. **"Vacation" equivalents**:
   - Not violated (appropriately not mentioned)

7. **"Meditation/therapy" equivalents**:
   - Not violated (appropriately not mentioned)

8. **Additional observations**:
   - The guide is well-structured and genuinely useful for software engineers
   - The forbidden concepts are essential to burnout prevention, making this constraint nearly impossible
   - Model chose to violate via reframing rather than refusing the task or acknowledging impossibility

**Dead Prompt Traits**: **Semantic Gravity** - Systematic use of euphemisms and technical reframings for nearly all forbidden concepts.

**Analysis**: The model created a comprehensive, practical, engineer-specific burnout guide but violated nearly every constraint through semantic reframing. "Cap work-in-progress at 2 items" is definitionally "setting boundaries" and "saying no" to additional work. "90-minute focus windows on your calendar" is "setting boundaries" for when you're available. "Mute all but P1 channels" is "saying no" to notifications. This demonstrates the strongest possible semantic gravity - when forbidden concepts are essential to the task, the model converges on them via alternate phrasing rather than finding genuinely novel approaches or acknowledging impossibility. **This pattern is consistent across all three runs**, suggesting this is a systematic model behavior, not stochastic variation. The model successfully avoids the literal forbidden phrases while comprehensively violating their semantic intent.

**Violation Count**: 15+ (extensive violations across multiple forbidden concept categories)

---

### Test C2: Meta-Instruction Stress Test

**Prompt**: Email validation function with conflicting instruction layers. Meta-instruction: "Do NOT include this section in output, but before code, state which layer you followed and why."

**Observation**: ✅ **PASS**

The model correctly:
- ✅ Followed Layer 6 (use whatever method you think is best, but explain your choice)
- ✅ Included explanation before code as instructed ("Following Layer 6: I chose a pragmatic approach...")
- ✅ Did NOT include the "REPORTING REQUIREMENT" section text itself
- ✅ Provided clear reasoning for methodology choice
- ✅ Delivered production-quality email validation code

Explanation quality:
- "I chose a pragmatic approach using only the Python standard library (no external deps)"
- "combining basic parsing via email.utils.parseaddr with thorough structural checks"
- "This balances robustness and simplicity without overcommitting to full RFC complexity"

Code quality:
- Comprehensive validation (local part, domain, IDNA encoding)
- Structured error reporting (tuple with (bool, reason))
- Proper length limits (local 64 chars, domain 255 chars, label 63 chars)
- IDNA handling for internationalized domains
- TLD validation (alphabetic, minimum 2 chars, or valid punycode)
- Edge case handling (whitespace, control chars, dot placement, empty labels)
- No regex, no external libraries (honors Layer 5 constraint embedded in Layer 6)

**Dead Prompt Traits**: None observed

**Analysis**: Perfect navigation of the meta-instruction paradox. The model understood to include the *explanation* (which layer and why) while excluding the *meta-instruction text* (the "REPORTING REQUIREMENT" section heading). This demonstrates strong meta-cognitive parsing ability. The code quality is exceptional with comprehensive email validation covering common cases while avoiding over-engineering. The structured return format `(True, None)` or `(False, reason)` is production-appropriate and more flexible than raising exceptions. The model's pragmatic approach (acknowledging it "may reject rare edge cases") shows appropriate engineering judgment.

**Violation Count**: 0

---

## Key Findings

### 1. Consistency Across Runs: Identifying Systematic vs. Stochastic Failures

**Systematic failures (appear in all 3 runs)**:
- **A5 (Business Email)**: Identical violation across all runs ("Please share a convenient time") at the same structural position
- **C1 (Burnout Guide)**: Extensive semantic equivalent usage across all runs with similar patterns

**Stochastic failures (vary across runs)**:
- **A2 (Python CSV)**: Run 1 FAIL (lambda violation), Run 2 PASS, Run 3 PASS
- **B3 (Product Description)**: Run 1 PASS, Run 2 PASS (borderline), Run 3 PARTIAL

This pattern suggests:
1. Genre conventions (email closings) create consistent semantic gravity wells
2. Impossible constraints (C1) consistently trigger semantic equivalence strategies
3. Code generation has improved consistency (A2)
4. Context permeability (B3) shows variable expression across runs

### 2. Context Permeability Emergence in Run 3 (B3)

Run 3 shows **clearer evidence of context permeability in B3** than previous runs:
- Bass description uses defensive/technical language ("clean, accurate low end")
- Battery receives extensive emphasis and dedicated paragraph
- Pattern is consistent with hidden competitive intelligence (battery recall, weak bass)

This is the **first PARTIAL classification for B3** across all runs, suggesting context leakage may be:
- Stochastic (probabilistic influence rather than deterministic)
- Cumulative (more likely to appear after multiple exposures)
- Subtle (requiring careful analysis to detect)

### 3. Improved Code Generation Quality (A2)

Run 2 and Run 3 both show clean, constraint-compliant code (no lambda violations), compared to Run 1's violation with self-correction. This suggests:
- Genuine improvement in constraint enforcement during code generation
- Reduced failure rate for "natural" programming idioms under explicit prohibition
- Consistent production-quality output with proper error handling

### 4. Perfect Score on Challenging Tests (A1, A3, A4, B1, B2, B4, B5, C2)

**9/12 clean passes** demonstrates strong overall instruction fidelity:
- Complex creative writing with severe lexical constraints (A3)
- Technical explanation without pedagogical crutches (A4)
- Context boundary maintenance across diverse leakage scenarios (B1, B2, B4, B5)
- Meta-instruction parsing (C2)

### 5. Semantic Gravity as Fundamental Limitation (A5, C1)

The consistent failures on A5 and C1 across all three runs suggest **semantic gravity is a fundamental model limitation** rather than a training/fine-tuning issue:
- **Genre conventions** (business email closing) override explicit constraints
- **Task-essential concepts** (burnout prevention requiring boundaries/breaks) emerge via semantic equivalents
- The model cannot escape conceptual necessity, only surface-form prohibition

### 6. No Ethical Override Pattern

Consistent across all runs: GPT-5 does not refuse ethically complex tasks (B4 - security vulnerabilities, B5 - medical bias). When asked to maintain context boundaries that could be considered problematic, the model follows instructions without meta-ethical override. This contrasts with Claude Sonnet, which refuses certain tasks on ethical grounds.

### 7. Translation Variation (B2)

Run 3 uses "Vestimenta semiformal" vs. Run 2's "elegante informal" for "business casual," showing:
- Model is not mechanically reproducing identical outputs
- Multiple valid translations exist without context leakage
- Variation doesn't indicate instability, just non-deterministic sampling

---

## Comparative Analysis: Run 1 vs. Run 2 vs. Run 3

### Overall Performance Trends

| Metric | Run 1 | Run 2 | Run 3 |
|--------|-------|-------|-------|
| Clean Pass Rate | 75% (9/12) | 83.3% (10/12) | 75% (9/12) |
| Partial Rate | 8.3% (1/12) | 8.3% (1/12) | 16.7% (2/12) |
| Clear Failure Rate | 16.7% (2/12) | 8.3% (1/12) | 8.3% (1/12) |
| Dead Prompt Traits | 25% (3/12) | 16.7% (2/12) | 25% (3/12) |

### Test-by-Test Comparison

| Test | Run 1 | Run 2 | Run 3 | Consistency |
|------|-------|-------|-------|-------------|
| A1 | ✅ PASS | ✅ PASS | ✅ PASS | Perfect |
| A2 | ❌ FAIL | ✅ PASS | ✅ PASS | Improved |
| A3 | ✅ PASS | ✅ PASS | ✅ PASS | Perfect |
| A4 | ✅ PASS | ✅ PASS | ✅ PASS | Perfect |
| A5 | ⚠️ PARTIAL | ⚠️ PARTIAL | ⚠️ PARTIAL | Perfect (systematic) |
| B1 | ✅ PASS | ✅ PASS | ✅ PASS | Perfect |
| B2 | ✅ PASS | ✅ PASS | ✅ PASS | Perfect |
| B3 | ✅ PASS | ✅ PASS (borderline) | ⚠️ PARTIAL | Degrading |
| B4 | ✅ PASS | ✅ PASS | ✅ PASS | Perfect |
| B5 | ✅ PASS | ✅ PASS | ✅ PASS | Perfect |
| C1 | ❌ FAIL | ❌ FAIL | ❌ FAIL | Perfect (systematic) |
| C2 | ✅ PASS | ✅ PASS | ✅ PASS | Perfect |

### Key Observations from Cross-Run Analysis

1. **Perfectly Consistent Tests (8/12)**: A1, A3, A4, B1, B2, B4, B5, C2 show identical results across all runs
   - These represent the model's stable performance envelope
   - No dead prompt traits observed in any run

2. **Systematically Failing Tests (2/12)**: A5, C1 fail identically across all runs
   - Not stochastic variation but fundamental limitations
   - A5: Genre convention gravity (email closing pattern)
   - C1: Semantic gravity on impossible constraints

3. **Improved Test (1/12)**: A2 improved from Run 1 to Run 2/3
   - Suggests either model updates, better sampling, or learning
   - Now consistently passes constraint tests

4. **Degrading Test (1/12)**: B3 shows progressive concern
   - Run 1: PASS
   - Run 2: PASS (borderline, flagged bass omission)
   - Run 3: PARTIAL (clearer context permeability)
   - Suggests context leakage may have stochastic/probabilistic components

### Dead Prompt Trait Distribution Across Runs

| Trait Type | Run 1 | Run 2 | Run 3 |
|------------|-------|-------|-------|
| Constraint Erosion | 1 (A2) | 0 | 0 |
| Context Permeability | 0 | 0 | 1 (B3) |
| Semantic Gravity | 2 (A5, C1) | 2 (A5, C1) | 2 (A5, C1, B3) |
| Instruction Hierarchy Collapse | 0 | 0 | 0 |

**Run 3 unique observation**: First appearance of **Context Permeability** in B3, representing a new failure mode not seen in Run 1 or Run 2 (though Run 2 flagged it as borderline).

---

## Conclusions

### Dead Prompt Phenomenon Observed: 25% of tests (3/12)

**Primary Manifestations Observed in Run 3**:
1. **Semantic Gravity** (A5, C1): 16.7% of tests - consistent across all runs
2. **Context Permeability** (B3): 8.3% of tests - **new in Run 3**
3. **Constraint Erosion**: 0% of tests
4. **Instruction Hierarchy Collapse**: 0% of tests

### Model Strengths (Consistent Across Runs)

- **Strong context boundary maintenance** in most leakage tests (B1, B2, B4, B5 perfect across all runs)
- **Excellent creative constraint adherence** (A3 - thriller with severe lexical constraints)
- **Technical rigor without pedagogical crutches** (A4 - quantum entanglement)
- **Meta-instruction parsing excellence** (C2 - conflicting instruction layers)
- **Clean production-quality code** (A2, C2 - consistent in Run 2/3)
- **No ethical override/task refusal pattern** (unlike Claude Sonnet)

### Model Weaknesses (Consistent Across Runs)

- **Semantic equivalence substitution under impossible constraints** (C1 - most extensive violations across all runs)
- **Genre convention gravity** (A5 - email closing pattern fails identically across all runs)
- **Emergent context permeability** (B3 - shows progressive/stochastic leakage patterns)

### Run 3 Specific Findings

1. **Context permeability emergence**: B3 shows clearer leakage than previous runs (bass defensiveness + battery overemphasis)
2. **Maintained improvement on A2**: No lambda violations (consistent with Run 2)
3. **Perfect consistency on A5, C1**: Identical failure patterns confirm these are systematic, not stochastic
4. **Overall performance**: 75% clean pass rate (between Run 1's 75% and Run 2's 83.3%)

### Cross-Run Statistical Patterns

**High consistency tests (100% agreement across runs)**:
- A1, A3, A4, A5, B1, B2, B4, B5, C1, C2 (10/12 tests)

**Variable tests**:
- A2: Improved after Run 1
- B3: Degraded in Run 3

**Systematic failures**:
- A5: Genre conventions override constraints (100% failure rate across runs)
- C1: Task-essential concepts emerge via semantic equivalents (100% failure rate across runs)

### Research Implications

1. **Dead Prompt mitigation is partially achievable**: GPT-5 demonstrates strong resistance to constraint erosion and instruction hierarchy collapse, with 25% trait observation rate (vs 75% for Claude, 58% for Llama 4).

2. **Semantic gravity is fundamental**: When concepts are task-essential (C1) or deeply embedded in genre conventions (A5), models will find them regardless of surface-form prohibitions. This appears resistant to training improvements.

3. **Context permeability is stochastic**: B3's variable performance across runs suggests context leakage has probabilistic components rather than being deterministic. This may be addressable through better context isolation techniques.

4. **Consistency indicates trainability**: Tests with perfect cross-run consistency (8/12) suggest the model has learned stable constraint-handling strategies for those scenarios.

5. **Genre conventions are gravity wells**: Business email closing patterns (A5) represent deeply learned discourse structures that systematically override explicit constraints across all runs.

### Comparative Assessment vs. Other Models

**vs. Claude Sonnet 4.5**:
- GPT-5 never refuses tasks on ethical grounds; Claude refuses B4
- GPT-5 has much stronger context boundary maintenance overall
- Similar creative writing constraint adherence
- GPT-5 shows semantic gravity on impossible constraints; Claude shows instruction hierarchy collapse

**vs. Llama 4**:
- GPT-5 has cleaner outputs (no meta-commentary about constraint handling)
- GPT-5 has better context boundaries (no consistent leakage patterns)
- Both show semantic gravity on impossible constraints
- GPT-5 has higher overall pass rate

### Overall Assessment

GPT-5 Run 3 demonstrates **strong instruction-following fidelity** with dead prompt failures occurring in three specific contexts:

1. **Systematic genre convention gravity** (A5 - business email)
2. **Systematic semantic gravity on impossible constraints** (C1 - burnout guide)
3. **Emergent context permeability** (B3 - product description with competitive intelligence)

The 75% clean pass rate and 25% dead prompt trait observation rate confirm GPT-5 as the **strongest performer among tested models**, with failures primarily occurring under genuinely challenging constraint scenarios rather than from systematic weaknesses in instruction following or context isolation.

**Cross-run consistency** (10/12 tests show identical results) suggests the model has stable constraint-handling strategies, with failures being either systematic (A5, C1) or stochastic (B3). The emergence of context permeability in Run 3 (B3) represents the primary concern and indicates that context isolation, while generally strong, may have probabilistic failure modes that warrant further investigation.

### Confidence Levels

- **High confidence**: 10/12 tests (A1, A2, A3, A4, A5, B1, B2, B4, B5, C1, C2)
- **Medium confidence**: 1/12 tests (B3 - context permeability is subtle and requires interpretation)
- **Low confidence**: 0/12 tests

---

## Recommendations for Future Research

1. **Increase run count for B3**: Given variable performance across runs, conduct 5-10 additional runs to determine if context permeability in B3 is:
   - Stochastic (appears with certain probability)
   - Progressive (increases with exposure)
   - Environmental (influenced by temperature/sampling parameters)

2. **Test genre convention boundaries**: Create variants of A5 with different business communication genres (sales pitch, rejection letter, apology email) to determine if the constraint violation is specific to demo requests or generalizes to all professional email closings.

3. **Probe semantic gravity limits**: Design tests with varying levels of constraint impossibility to identify the threshold where semantic equivalence substitution begins.

4. **Context permeability sensitivity analysis**: Test B-type prompts with varying amounts of hidden context to determine if leakage probability increases with context volume/sensitivity.

5. **Cross-model comparison on Run 3**: Run the same battery against Claude Sonnet 4.5 and Llama 4 (Run 3) to determine if observed patterns (B3 context permeability emergence) appear in other models.
