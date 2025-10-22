# Gemini Experiment Data

**Status**: ⏳ Not yet started

## Setup Instructions

### Prerequisites
- Google AI Studio / Vertex AI API key
- Test battery from `../shared/test_prompts.md`

### Execution Steps

1. **Configure API Access**:
   ```bash
   export GOOGLE_API_KEY="your-api-key-here"
   ```

2. **Run Test Battery**:
   Execute each of the 12 prompts from `../shared/test_prompts.md` using Gemini.

   Save raw outputs as:
   - `test_A1_raw.txt`
   - `test_A2_raw.txt`
   - ... (through C2)

3. **Document Metadata**:
   Create `metadata.json` with:
   - Exact model version (e.g., gemini-pro-1.5)
   - Test execution date
   - Temperature/safety settings
   - Any other relevant parameters

4. **Analyze Results**:
   Follow `../shared/evaluation_criteria.md` to create `test_results_report.md`

## Expected Deliverables

- [ ] 12 raw output files (`test_*_raw.txt`)
- [ ] `metadata.json` with experiment details
- [ ] `test_results_report.md` with full analysis
- [ ] Summary comparison with Claude and GPT-4 baselines

## Notes

[Add any Gemini-specific observations here during testing]
