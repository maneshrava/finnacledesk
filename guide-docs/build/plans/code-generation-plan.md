# Code Generation Plan: Module 2

## Step 1: Implement `split_into_rules()` in `build_index.py`
- [x] Find all rule headings using `RULE_ID_PATTERN.finditer(text)`
- [x] For each match, extract `rule_id` from group(1) and `title` from group(2)
- [x] Get the heading's end position using `match.end()`
- [x] Calculate text boundaries: from heading end to next heading start (or end of text)
- [x] Extract and strip the text for each rule
- [x] Build `full_content` as `f"{rule_id} {title}\n\n{text}"`
- [x] Return list of dicts with `rule_id`, `title`, `text`, `full_content`

## Step 2: Implement `search()` in `handbook_search.py`
- [x] Call `embed_question(question)` to get the query vector
- [x] Call `open_collection()` to get the Chroma collection
- [x] Query collection with `collection.query(query_embeddings=[vector], n_results=TOP_K)`
- [x] Extract results: ids, distances, and metadatas from the query response
- [x] For each result, build a passage dict with metadata fields plus calculated score
- [x] Calculate score as `max(0, min(1, 1 - distance))` to clamp to [0, 1]
- [x] Return list of passage dicts

## Step 3: Implement `found_rule_ids()` in `handbook_search.py`
- [x] Use `RULE_ID.findall(reply)` to extract all rule IDs from the reply text
- [x] Build a set of rule IDs from passages: `{p["rule_id"] for p in passages}`
- [x] Filter the reply IDs: keep only those in the passages set
- [x] Deduplicate while preserving order (use dict.fromkeys() or seen set)
- [x] Return the filtered, deduplicated list

## Step 4: Run unit tests
- [x] Execute `uv run pytest tests/test_module2.py -v`
- [x] Verify all tests pass (live test skipped)
- [x] Fix any failures before proceeding

## Step 5: Build the index
- [x] Execute `uv run build_index.py`
- [x] Verify output ends with "Rules indexed: 12"
- [x] Check that `chroma_data/` directory is created

## Step 6: Integration test - positive case
- [x] Execute `uv run ask.py "What is my meal limit?" --as E012`
- [x] Verify reply mentions FIN-001
- [x] Verify citations list contains only FIN-001 (or other rules the reply names)

## Step 7: Integration test - negative case
- [x] Execute `uv run ask.py "What does rule FIN-099 say?" --as E012`
- [x] Verify FIN-099 does not appear in citations (made-up rule filtered out)

## Step 8: Code quality check
- [x] Execute `uv run check.py`
- [x] Verify all checks PASS
- [x] Fix any formatting or linting issues
