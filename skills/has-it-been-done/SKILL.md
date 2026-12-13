---
name: has-it-been-done
description: Check whether a research idea has already been done by tracing mechanisms across papers, public implementations and adjacent fields. Use for 有没有人做过、研究撞题、论文和代码查新、最强竞品、还剩什么贡献, or a pre-experiment novelty check. Give a falsifiable remaining claim and a stop rule.
---

# Has It Been Done?

Answer in the user's language. Start with what the strongest prior work already does, what is still uncertain and whether to proceed, narrow the claim or stop. Do the searches. A plan alone is insufficient unless requested.

## Freeze the question

- Read relevant project instructions, any designated idea registry, recent decisions, failed attempts, baseline code and available results. Keep existing IDs. If several projects or tasks share a name, identify the active input and output first. Separate alternatives if ambiguity remains.
- Restate the idea with one concrete input, a baseline decision, the proposed change and an observable outcome. Identify what stays fixed, what varies, what is available at inference, and what would disprove the claim. Identify the strongest cheap explanation for a gain.
- Split claims about the problem, mechanism, supervision, evaluation and cost. Write down both the broad claim and the specific combination before searching. Mark later changes explicitly. A narrower mechanism cannot retroactively rescue the original claim.
- Use public technical terms in queries. Keep unpublished details, local paths, private data and conversation excerpts out of external requests. If browsing is unavailable or excluded, bound the answer to supplied material.

## Look for evidence against novelty

Use [the search procedure](references/search.md) for coverage, reproducible queries and evidence standards. Unless the user narrows scope, do both a recent sweep (past calendar month through the actual check time) and an unrestricted historical search.

1. Search papers and implementations independently. Search the task, the mechanism without the task name, older terminology, alternative explanations, and related fields. Follow references, citing work, author pages, forks and versions. Repeat using terms discovered in the closest hits.
2. Read the relevant original method, appendix and evaluation. Inspect the actual source path from input to decision and evaluator when available. A paper can settle priority even without code. A working implementation can predate a paper. Log disagreements rather than choosing whichever supports the idea.
3. Map each material claim to its strongest single precedent, including unpublished public implementations and the project's own prior attempts. Distinguish **directly covered**, **partly covered**, **adjacent**, **no direct match found in scope**, and **unresolved**. Cite a section, figure or code location. Give the smallest input where behavior would differ. Do not treat unverified behavior as absent.
4. Give competitors every documented capability together as a thought experiment. Label combinations as hypothetical unless demonstrated in one system. Ask what still fails and why it matters to the user. A renamed module, a new dataset alone or an untried combination does not establish a method contribution. If nothing survives, say so.

## Decide whether a test is worth running

- Select the closest direct method, strongest applicable traditional or rule-based approach, and a matched negative control. Describe their actual decisions in plain words. Include an equal-budget random or fixed policy for active selection. Distinguish conceptual competitors from runnable baselines and comparable scores.
- Design one cheap paired test on held-out examples. Freeze the input, candidates, backbone, training data and budget where applicable. Vary only the proposed reason for improvement. Match nuisance variables. Add a case that should change and one that should not. Check leakage through cached features, sampling, labels, or privileged information.
- Check whether existing data can actually distinguish the outcomes. Missing labels are unknown. Count eligible independent pairs if available, flag proxies and the smallest missing annotation. Separate training feasibility from testability.
- State the primary metric, cost and quality constraints, and what a tie, loss or ambiguous result means. Distinguish component gains from end-to-end impact and subgroup wins from broad improvement. Retract the causal explanation if the matched control explains the gain. Do not invent thresholds, sample sizes or measurements.
- Propose the test only unless execution was authorized. Respect project rules for updating an existing record. Do not start experiments, contact authors or publish internal findings as part of a check.

## Deliver the decision

Keep the first answer short. Show the most decisive evidence first, usually two or three works. Include contrary findings even when the verdict is favorable.

1. **Verdict** for the original claim and the narrower claim, with a plain example.
2. **Closest work** in a small table. For each, link the paper and code when available, state what it already does, what actually differs, and whether scores can be compared.
3. **Decision** with the strongest remaining hypothesis, a discriminating test and a concrete reason to stop. If the gap is unresolved, name the missing evidence that could change the verdict.
4. **Coverage** with dates, platforms, search depth, deduplicated counts where supported and important gaps. Separate hits from inspected full texts and checked implementations. Never infer worldwide absence from a search.

For a broad audit keep a compact search ledger using [the reference format](references/search.md#ledger). Link it if saved. Avoid a separate report unless requested or required by the project. When updating a prior check, lead with what changed and which decision it affects.
