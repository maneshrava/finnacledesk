# Requirements Verification Questions - Module 2

## Assumptions

1. **The handbook format is stable**: Each rule starts with a heading matching `### **RULE-ID Title**` (for example `### **FIN-001 Meals**`), and a rule's text runs until the next heading or the end of the handbook.

2. **Score range normalization**: Chroma returns cosine distance (0 = identical, 2 = opposite). We convert this to a similarity score where 1 = perfect match, 0 = completely different, by computing `1 - distance` and clamping the result to the range [0, 1].

3. **Rule ID citation matching**: When checking if a reply cites a rule, we look for the exact rule ID format (letters-dash-three-digits, such as FIN-001) anywhere in the reply text.

## Questions

### Q1: What should happen if the handbook contains malformed rules?

If `split_into_rules()` encounters a section that looks like it might be a rule but doesn't match the pattern exactly, should we:

**A)** Skip it silently and only return properly formatted rules
**B)** Log a warning but skip it
**C)** Raise an error and stop processing
**D)** Try to parse it with relaxed rules
**E)** Other (please describe)

**Recommended: A** — The handbook is controlled by the Finance team and the given `RULE_ID_PATTERN` is strict. Silently skipping malformed sections keeps the code simple and matches the test expectation of exactly 12 rules.

[Answer]:A

---

### Q2: How should we handle Chroma returning negative distances?

Cosine distance should be in [0, 2], but if Chroma returns a negative value due to floating-point errors, should we:

**A)** Clamp the final score to [0, 1] after computing `1 - distance`
**B)** Raise an error
**C)** Log a warning and treat it as distance 0
**D)** Other (please describe)

**Recommended: A** — Clamping is defensive programming and handles edge cases gracefully. The requirement says "kept between 0 and 1", which implies clamping.

[Answer]:A

---

### Q3: Should `found_rule_ids()` be case-sensitive when matching rule IDs?

The rule ID pattern is uppercase (FIN-001), but if Gemini writes "fin-001" or "Fin-001" in the reply, should we:

**A)** Only match exact uppercase (FIN-001)
**B)** Match case-insensitively
**C)** Normalize both the reply and the passage IDs to uppercase before matching
**D)** Other (please describe)

**Recommended: A** — The given `RULE_ID` pattern in `handbook_search.py` matches `\b[A-Z]+-\d{3}\b`, which is strictly uppercase. Gemini is instructed to cite rule IDs correctly, and the test expects exact matching.

[Answer]:A

---

### Q4: Should `found_rule_ids()` preserve duplicate mentions in the reply?

If the reply mentions "FIN-001" three times, should the returned list contain:

**A)** FIN-001 once (deduplicated)
**B)** FIN-001 three times
**C)** Other (please describe)

**Recommended: A** — The requirement says "in the order the reply first names them", which implies deduplication. Citations should list each source once.

[Answer]:A

---

### Q5: What if `search()` is called before the index exists?

If someone calls `search()` without running `build_index.py` first, should we:

**A)** Let it fail with the error from `open_collection()` (FileNotFoundError)
**B)** Return an empty list
**C)** Raise a custom error message
**D)** Other (please describe)

**Recommended: A** — The given `open_collection()` already raises a clear `FileNotFoundError` with instructions. We should let that error propagate; it's already handled in `handler.py`.

[Answer]:A

---

### Q6: Should `full_content` include the markdown heading markers?

Each rule's `full_content` is what gets embedded. Should it be:

**A)** `"{rule_id} {title}\n\n{text}"` (clean text, no markdown)
**B)** `"### {rule_id} {title}\n\n{text}"` (preserve heading format)
**C)** Other (please describe)

**Recommended: A** — The docstring specifies `f"{rule_id} {title}\n\n{text}"`. Clean text without markdown formatting is better for embedding because it focuses on the semantic content, not the formatting.

[Answer]:A

---
