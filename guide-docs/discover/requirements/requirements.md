# Requirements: Module 2 - RAG over the handbook

## Goal

Enable FinnacleDesk to answer Finance questions from the company handbook instead of Gemini's general knowledge. The desk must show sources that are verifiable: only rule IDs that the vector search actually found, never IDs that Gemini invents.

## Functional Requirements

### FR1: Parse the handbook into searchable passages
**What:** Split the handbook into one passage per rule, extracting the rule ID, title, and text from each heading and its content.

**How:** The `split_into_rules()` function uses the given `RULE_ID_PATTERN` to find headings like `### **FIN-001 Meals**`. Each rule's text runs from the end of its heading line to the start of the next heading (or the end of the handbook). The function returns a list of dicts with `rule_id`, `title`, `text`, and `full_content` (formatted as `"{rule_id} {title}\n\n{text}"`).

**Test:** Run `uv run pytest tests/test_module2.py::test_the_handbook_splits_into_its_12_rules` and verify it passes. Check that FIN-001's text contains "2,500" but not "FIN-003" (the next rule).

---

### FR2: Search the handbook by meaning
**What:** Given a question, return the TOP_K (5) most relevant handbook passages, ranked by semantic similarity.

**How:** The `search()` function calls `embed_question()` to convert the question into a vector, then queries the Chroma collection (opened by `open_collection()`) for the closest passages. Each result includes the passage metadata (`rule_id`, `title`, `text`, `source`) and a `score` from 0 to 1, calculated as `max(0, min(1, 1 - distance))` where `distance` is Chroma's cosine distance.

**Test:** Run `uv run pytest tests/test_module2.py::test_the_closest_rule_comes_first` with the fake embedder. Verify that passages are sorted by score (best first) and all scores are in [0, 1].

---

### FR3: Filter citations to verified sources only
**What:** From Gemini's reply, extract only the rule IDs that both (a) appear in the reply and (b) were actually found by the search.

**How:** The `found_rule_ids()` function uses the `RULE_ID` regex pattern (`\b[A-Z]+-\d{3}\b`) to find all rule IDs in the reply text. It keeps only IDs that appear in the `passages` list (checking each passage's `rule_id` field), returns them in the order they first appear in the reply, and deduplicates so each ID appears once.

**Test:** Run `uv run pytest tests/test_module2.py::test_a_made_up_rule_is_never_shown_as_a_source`. When the reply mentions FIN-099 (not in the passages), verify it does not appear in the citations list.

---

## Guardrails

### G1: Never show a made-up rule ID as a source
**Risk:** If Gemini invents a rule ID like FIN-099, showing it as a citation would mislead the Finance team.

**Enforcement:** `found_rule_ids()` returns only IDs present in the search results. The handler uses this list to build the citations, so a made-up ID is never shown even if Gemini writes it.

**Verification:** Test with the query "What does rule FIN-099 say?" — the reply may mention FIN-099, but the citations list must be empty.

---

### G2: Rules must not overlap in the index
**Risk:** If a rule's text includes the next rule's heading and content, search results would be wrong.

**Enforcement:** `split_into_rules()` stops each rule's text at the start of the next heading. The pattern matches only full headings (`### **ID Title**`), so plain mentions of rule IDs in text are ignored.

**Verification:** Check that FIN-001's text field contains "2,500" (from its own content) but not "FIN-003" (the next rule's ID).

---

### G3: Keep API keys secure
**Risk:** Leaking the Gemini API key would compromise the account.

**Enforcement:** Keys stay in `.env`. The given `embed_question()` reads from the environment; we don't change it. Before committing, run the key check command to verify no key appears in staged files.

**Verification:** At Finish stage, `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` prints nothing.

---

## Out of Scope

- Changing the embedding model or the distance metric (cosine is given)
- Handling multi-turn conversation or chat history (Module 1's simple flow continues)
- Improving the quality of Gemini's answers or the handbook text itself
- Adding more than TOP_K passages or making TOP_K configurable
