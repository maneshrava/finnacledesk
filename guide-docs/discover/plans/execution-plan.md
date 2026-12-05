# Execution Plan: Module 2 - RAG over the handbook

## Files to Change

### 1. `build_index.py` - Implement `split_into_rules()`
**What:** Fill in the function that parses the cleaned handbook markdown into structured rule passages.

**Changes:**
- Use `RULE_ID_PATTERN.finditer()` to find all headings matching `### **RULE-ID Title**`
- For each match, extract rule_id (group 1) and title (group 2)
- Extract the text from the end of the heading line to the start of the next heading
- Build `full_content` as `f"{rule_id} {title}\n\n{text}"`
- Return list of dicts with keys: `rule_id`, `title`, `text`, `full_content`

**Why first:** The index builder needs this before we can test search. It's also the foundation — without proper parsing, the search will return garbage.

---

### 2. `handbook_search.py` - Implement `search()`
**What:** Query the vector index and return the TOP_K most relevant passages with scores.

**Changes:**
- Call `embed_question(question)` to get the question vector
- Call `open_collection()` to get the Chroma collection
- Use `collection.query(query_embeddings=[vector], n_results=TOP_K)` to search
- For each result, extract metadata and calculate score as `max(0, min(1, 1 - distance))`
- Return list of dicts with keys: `rule_id`, `title`, `text`, `source`, `score`

**Why second:** Depends on the index existing (from step 1), but must work before we can filter citations.

---

### 3. `handbook_search.py` - Implement `found_rule_ids()`
**What:** Extract rule IDs from the reply that the search actually found.

**Changes:**
- Use `RULE_ID.findall(reply)` to get all rule IDs mentioned in the reply
- Build a set of rule IDs from the passages list for fast lookup
- Keep only IDs that appear in both the reply and the passages
- Preserve the order of first appearance in the reply
- Deduplicate (each ID appears once)

**Why third:** This is pure Python logic with no dependencies on the index. It filters the results from step 2.

---

## Tests to Run

### Unit tests (all three functions)
```bash
uv run pytest tests/test_module2.py -v
```
Expected: All tests pass except the `@pytest.mark.live` test (skipped by default).

### Integration test: Build the index
```bash
uv run build_index.py
```
Expected: Output ends with "Rules indexed: 12"

### Integration test: Query with citation verification
```bash
uv run ask.py "What is my meal limit?" --as E012
```
Expected: Reply cites FIN-001, and the citations list shows only FIN-001 (or other rules the reply actually names).

### Negative test: Made-up rule ID
```bash
uv run ask.py "What does rule FIN-099 say?" --as E012
```
Expected: No citation for FIN-099 appears (because the search never found it).

### Code quality
```bash
uv run check.py
```
Expected: All checks PASS.

---

## What We Will NOT Do

- Change the given helpers (`open_collection()`, `embed_question()`, `call_gemini()`, `download_handbook()`, `embed_passages()`, `build_index()`)
- Modify `handler.py`, `main.py`, or the UI
- Change `tests/test_module2.py` (it's locked)
- Adjust `chromadb` version (pinned at 1.5.9)
- Build any features beyond the three required functions
- Add configuration for TOP_K or the similarity threshold
- Handle chat history or multi-turn conversations (out of scope for Module 2)
