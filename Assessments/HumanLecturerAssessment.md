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
