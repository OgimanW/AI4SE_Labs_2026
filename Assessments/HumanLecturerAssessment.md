# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: good point about ability to work with CSVs being the relevant factor here; look up also other prompting techniquest like CoT, ToT, think tags, few-shot

## Task 2
- Awarded: 1b
- Commentary: missing visualisation - so I consider the one in Task 4; maybe one of the other prompting techniques might help you beat the 27%, however this usually means that you are constrained by LLM/agent, and even this number is likely higher than its real because it created wrong SQL queries in some cases, but correct response was empty result set, so they passed as correct; notice that RTF failed to deal with unsolvable task (line 67)

## Task 3
- Awarded: 1b
- Commentary: yeah, F1 score is a good choice for classification/retrieval tasks, as it balances precision (if something is retrieved, is it what we wanted?) and recall (how many of target items were not retrieved when they were supposed to be retrieved?)

## Task 4
- Awarded: 2b
- Commentary: nicely detailed and (self-)critical analysis, including the statistical tests; consider violin plots and parametric tests for further exploration of your options

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: I appreciate keeping the codebase neat (individual script per node, ...); if see correctly in code, you classify identified issues, and for different issue classes you return feedback to different points in the chain - this is a rather interesting design, cool (ah, I should have read the design report first); synthetic mini dataset for testing is also a great idea; fanning in/our per chunk/batch is a great usage of LangGraph framework; stratification of actionable issues is also a great idea (keeping minor issues aside); good that you cap the iterations; checking as many things as possible deterministically is a great design decision; the design report is very detailed, I appreciate the limitations section; the output document has great extra features - preface about how it was created, glossary, requirement classification on several axes (functional, ....; Patron, Demographic, and Usage Analysis, General, .... -> careful, when looking at specific requirement, it is hard to find its category, you have to scroll upwards and hope you do not miss a heading), validation summary (unresolved, minor notes); great work :) 
- Breakdown:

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

# Week 05 Designing
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: the PDF was nicely easy to read; nice that you started with ROSES; I particularly endorse the detailed questioning about implementation details you did not understand (this means you gave it some thought, which is what we wanted to achieve, and at the same time, have no way of enforcing) - models weaker than Claude might struggle with the format of your prompt and require at least newline-question number structure so that they do not lose or mix up the questions; Ivan would have loved your need for visualisations

## Task 2
- Awarded: 1.5b
- Commentary: btw Saga pattern (the way it is explained in your conversation) - something similar is in databases - atomic operations in transactions (transaction is a sequence of atomic operations that itself is treated as an atomic operation - if any part of it fails, all changes are discarded, so either it passes as a whole, or not at all); nothing wrong about glossary in ADR - if included at the end, at least it ensures people will read it just the way you meant it; cool that you again did not let it get away with terms you did not understand and requested visualisations; the ADR is nicely detailed, I miss explicit reasoning about WHY the final choice was made the way it was (there is at least reasoning about why alternatives were rejected in the comparison); also make sure that PDF is not the only version of your documents that you keep - it is hard to modify; best keep MD (if made by LLM) or some alternative, or docx if made by (office) humans, that can easily be modified, and treat PDF as a build artifact

## Task 3
- Awarded: 2b
- Commentary: I see the skill came with tradeoffs for you - some aspects better, some worse; you can try to mitigate this by refining the skill; your table marks some improvement in speed, but you rule that is not better in this case; in general, once you have navigated through a difficult conversation with your harness about a problem, or it performed a task really good, you can persist a recipe how to do this again in a skill, and when you perform similar task, it should be performed with more autonomy and require you to type less complicated prompts - of course, results differ across tasks; the Lukas-oriented quality of the skill is certainly intriguing, I wonder how that influenced the skill; maybe adding some quality gates or checklist at the end might somewhat improve its behavior; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on

# Week 06 Implementation
- Awarded: 5.75b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI commands are the most reasonable option here, so nice; nice touch about the .git cleanup

## Task 2
- Awarded: 1b
- Commentary: great choice with AST-aware chunking with size-based fallback; cool that you preface this with target repository analysis; nice that you enable processing also non-code files; there is a tradeoff when using whitelist of extensions - you might lose important files in a different repository, however, this also partially works as a safeguard - you know exactly what files you are processing and can set safety measurements accordingly

## Task 3
- Awarded: 1.75b
- Commentary: great that you use and embedding model (you are correct that a big code-oriented model would be an overkill for the scope of this assignment); TF-IDF with SVD on itself would not be much, but as a fallback it is cool - be aware that whenever you compute cosine or any other similarity, both embeddings must have been produced by the same embedder - if the database was created while being online (with embedder model) and then you made an offline request (fallback to TF-IDF), the result of cosine similarity would be basically a random number; however if you kept two instances of database (one made with embedder, the other with TF-IDF), and upon receiving a request you lookup similar vectors in a database corresponding to the way the vector you are currently working with was made, then this would be fine; cool that you made comparison of retrieval strategies

## Task 4
- Awarded: 0.5b
- Commentary: cosine for vector similarity is the default, but usually also the best, so nice; nice addition with filtering and ranking

## Task 5
- Awarded: 1b
- Commentary: great that your setup worked for most cases; great that you identify the failing cases and the cause of that; you are absolutely right that semantic similarity for this case does not necessarilly guarantee that you'll have access to dependences (which can be looked up deterministically); great catch about the code vs. description contradiction

## Bonus 1
- Awarded: 1b
- Commentary: you nicely employ the lessons learnt into the pipeline; great that it features a repair loop; I would argue that semantic similarity-based retrieved would work nicely as an addition to deterministic retrieval - e.g. to capture repository-level consistency, or non-obvious information

# Week 08 Dissecting
- Awarded: 5b out of 5b
- Commentary: task 1 -claude.md is a good option, note that output styles feature also works, alternatively system prompt can also be modified (claude --append-system-prompt) or fully replaced (claude --system-prompt) via CLI (or so I read it); task4 - I also found https://github.com/anthropics/claude-code/issues/27359 but perhaps overkill for this lab - a custom agent is a good option, nice that to see caveman; task 5 - nice to see a skill with code; task 6 - finally a good read in an assignment, also nice catch about subagents respecting claude.md - perhaps an expected behavior, right?; I know the content is AI-generated (eww) but for future iterations of the course I will require assignments to be thematically flavoured because this was refreshing

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.5b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0.5b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0.5b

## Task 9 - Stored configuration
- Awarded: 1b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 0b
