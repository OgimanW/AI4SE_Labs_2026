# Assessment by laguna-s-2.1

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The network is a clean 7-node LangGraph pipeline (4 LLM nodes on 3 distinct OpenAI models, 3 deterministic nodes) that turns a document directory into one structured requirements document with a glossary, blacklist, priority scale, per-requirement sources/candidates, and a capped critic+checks feedback loop. Extraction is per-chunk with a deterministic quote-grounding check, consolidation merges/supersedes/discards candidates, the writer adds names/descriptions/priorities, and the critic routes duplicate/conflict/vocabulary issues back to the responsible node. All ANS and OS requirements are addressed by dedicated agents and prompts; on the example corpus it produced 243 requirements + 36 blacklisted entries from 719 grounded candidates over 20 documents, with remaining issues honestly reported as unresolved warnings at the iteration cap.

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

### Evidence for each met requirement

**ANS1** - `network/graph.py:16-20` — the four LLM nodes `extractor`, `consolidator`, `writer`, `critic` (more than the required 3) each invoke the LLM via `structured_call` (`network/nodes/extractor.py:33`, `consolidator.py:141/161/180`, `writer.py:35`, `review.py:69`).

**ANS2** - `network/nodes/loader.py:1` — the Loader is documented and implemented as deterministic ("read files, assign DOC-IDs, chunk"); the Checks (`review.py:28`, "Deterministic validation") and Assembler (`assembler.py:1`, "final IDs, requirements.md/.json") nodes likewise perform no LLM calls.

**ANS3** - `network/graph.py:28` — the `critic` node routes via `route_after_critic` back to `consolidator`/`writer` (or `assembler`), and `review.py:85-98` implements the loop with a `max_iterations` cap; issues are carried in state and reprocessed each round.

**ANS4** - `network/config.py:5-10` — `MODELS` maps nodes to three distinct models: `gpt-5-mini` (extractor/writer), `gpt-5.6-luna` (consolidator), `gpt-6-luna` (critic); confirmed by `output/run_log.json:4-9` (3 distinct models, 0 failed).

**ANS5** - `network/graph.py:2,13-14` — the network is assembled with `StateGraph` from `langgraph.graph`, with `START`/`END` edges, `Send` fan-out and conditional edges; per-node state flows through `network/state.py` (TypedDict with `Annotated` reducers).

**OS1** - `network/nodes/assembler.py:52-99` (`_md`) renders one Markdown document with fixed sections 1 (Input documents) through 7 (Validation summary); the identical structure is also emitted as `output/requirements.json` (`assembler.py:107`), e.g. `output/requirements.md:7`.

**OS2** - `network/nodes/assembler.py:18` — final IDs are assigned sequentially (`REQ-001`…`REQ-243`, `DIS-001`…`DIS-036`), and `review.py:33-35` verifies reference uniqueness (`len(refs) != len(set(refs))` raises a duplicate-id issue).

**OS3** - `network/nodes/consolidator.py:91-108` — the consolidator decides `merge`/`supersede`/`discard` for every candidate against accepted requirements; the critic flags `duplicate` issues (`review.py:13`, `CRITIC_TARGET`) and `_apply_repairs` (`consolidator.py:116-120`) merges them back in.

**OS4** - `network/nodes/assembler.py:31-34` — each requirement carries `sources` (`doc_ids`) and `candidates` (`merged_from`); the document shows these on every entry (e.g. `output/requirements.md:94` "Sources: DOC-04, DOC-15, DOC-20 · Candidates: C-055…") and maps DOC-ids to files in section 1 (`assembler.py:27`).

**OS5** - `network/prompts.py:115-129` (WRITER_SYSTEM) requires a 3-8 word `name` and a one-paragraph `description` of 2-4 sentences; `network/nodes/review.py:38-41` and `config.py:33` enforce non-empty name/description and a ≥20-word paragraph, so all 243 requirements have both.

**OS6** - `network/config.py:42-48` defines the MoSCoW `PRIORITY_SCALE`, rendered in section 3 of the document (`network/nodes/assembler.py:28`; `output/requirements.md:36-43`); each requirement gets a `priority` + `priority_rationale` from writer cues (`prompts.py:122-126`) and `review.py:42` validates them.

**OS7** - `network/prompts.py:88-89` (GLOSSARY_USER/BATCH_USER) injects canonical terms and synonyms to avoid, which the consolidator (`consolidator.py:175`) and writer (`writer.py:31`) consume; `review.py:20` (`_synonym_hits`) and `review.py:46` flag vocabulary misuse, and the critic checks conflicts/vocabulary (`prompts.py:145-147`).

**OS8** - `network/prompts.py:4-33` (EXTRACTOR_SYSTEM) instructs the extractor to extract EVERY candidate (one item per need, no judging/discarding at extraction); `review.py:51-57` flags any candidate not in a requirement or the blacklist so it is reprocessed — the run reported 719/719 candidates accounted for (`output/run_log.json`).

**OS9** - `network/nodes/assembler.py:35-39` builds the `discarded` list and `assembler.py:77` renders "## 6. Discarded requirements (blacklist)" with each entry's original statement, sources, category, explanation and conflicts-with; the output contains 36 entries `DIS-001`…`DIS-036` (`output/requirements.md:1883+`).
