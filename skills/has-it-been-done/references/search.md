# Search procedure

## Build the search space

Use the user's dates and time zone. Otherwise start at local midnight on the same day of the previous month (clamp to its last day), end at the actual search time and record both offsets. Pad date-only filters to cover UTC boundaries, then filter precise timestamps. Retain uncertain day-only records separately. An index's latest visible entry may lag behind the cutoff.

Generate small queries from these families. Keep the mechanism-only pass free of the project's name.

| Family | Example for a fictional document retrieval idea |
| --- | --- |
| Same input and target | document retrieval, passage ranking, query expansion |
| Intervention and observable | selective reranking, query routing, calls saved at fixed recall |
| Alternative vocabulary | cascade, deferral, early exit, learning to rank |
| Adjacent mechanism | selective prediction, value of information, adaptive computation |
| Counterargument | fixed budget threshold, uncertainty heuristic, random routing |
| Named recovery | exact titles, authors, project aliases, distinctive function names |

Use English plus local terms where useful. Test a known relevant older work to catch a broken query. If missing, try its title directly and expand the family. For each serious lead, look for earlier versions, references, later citations, competitors mentioned in comparisons and independent implementations. Look specifically for work that invalidates the *remaining* claim.

## Papers

- Check a relevant preprint index (arXiv for ML), a publication index such as Crossref or OpenAlex, and the field's official proceedings or publisher. Check OpenReview for submissions, reviews, withdrawals and workshops where relevant. Follow citations through Semantic Scholar, OpenAlex, Scholar or another accessible index. Add specialist indexes for other fields.
- Example arXiv Atom query fragment: `(ti:"query routing" OR abs:"selective reranking") AND submittedDate:[YYYYMMDDHHMM TO YYYYMMDDHHMM]`. Page with `start` and `max_results`. Search revisions separately and inspect version history. Use the Crossref works query with `query.bibliographic` and publication-date filters. Record any top-k sampling.
- Separate first public version, revisions introducing the feature, acceptance and publication. Merge DOI, preprint family and proceedings versions into one work while retaining dates and relevant changes. Verify homonyms by authors and project links.
- For decisive claims, inspect methods, equations, appendices, comparison tables and failure cases. Abstracts and search snippets are leads. Cite the version and precise location. Preserve distinctions between training scores and held-out results, single-stage and total latency, different supervision, task budgets, splits, hardware and metric definitions.

## Code, models and data

- Search GitHub independently of paper titles. Run separate `created:` and `pushed:` ranges with forks included, then search named repositories without dates. Check README text and code symbols independently. Cross-check author or lab links, Hugging Face models, datasets and Spaces, and relevant GitLab, ModelScope, Zenodo or other field-specific hosts. Report missing access.
- Optional Python 3.10+ helper, run from the skill directory using public terms and an explicit offset. Substitute the actual window. It sends only repository search queries to GitHub without credentials and prints JSON to stdout.

```sh
python scripts/github_sweep.py --start 2025-01-01T00:00:00+08:00 --end 2025-02-01T12:00:00+08:00 --term '"query routing"' --term '"selective reranking"'
```

- The helper searches names and descriptions, keeps repository IDs, fork flags and page counts, and filters exact times. It does not search file bodies. Exit 1 indicates incomplete coverage and still emits the ledger. For capped queries split by date or terms. On throttling respect retry guidance or switch to accessible pages. Use targeted author and source searches to recover misses. A failed request is not a zero. See [GitHub search limits](https://docs.github.com/en/rest/search/search) and [repository filters](https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories).
- The push filter uses the latest push visible at lookup time. It can miss a repository active inside a historical window that was pushed again later. Inspect commit and release history for named projects. A repository creation date is not necessarily its first public date.
- Inspect project provenance, license, branch, relevant release or revision and dependencies. Trace a concrete example from caller through configuration, decision function, returned action and metric. Check whether the path is enabled by default, optional, an example, a stub or unreachable. Link a versioned file and lines when possible. Verify that a recent push touched the mechanism before calling it new.
- Record code availability separately from weights, data, training, inference and evaluation. Distinguish author release, reproduction, independent implementation, fork with a meaningful change, project page, demo and weights only. Public visibility alone says nothing about license or reproducibility. Do not execute unfamiliar code for a static review.

## Ledger

Keep the smallest record that permits another person to repeat the search. Reuse an existing project record when appropriate.

- Per query: source, URL or exact terms, date basis, time zone, cutoff, pages or cap, hits returned, retained IDs, errors and fallback. Keep unavailable totals unknown.
- Per work: canonical title and aliases, DOI or stable paper ID, version dates, linked repository IDs and parent, precise evidence locations, verified behavior, unmatched operation, judgment and remaining uncertainty.
- Count each scientific work once across versions and mirrors. Preserve materially different forks as implementations. Report hit counts per platform separately. Avoid adding overlapping groups. Verify links against the claimed item.
- Finish when task-specific, mechanism-only, historical and code searches have been attempted, closest contradictions resolved or flagged, and a follow-up with newly learned terms yields no stronger match or a real access or scope limit is reached. State what is incomplete.

## Example decision, fictional

A paper routes difficult queries to a heavier model. A separate public implementation reranks whenever the top two scores are close. Both cover selective compute. Neither observation establishes whether a new learned router detects ambiguity beyond the score gap. Hold retrieved candidates, model and number of reranked queries fixed. Compare learned routing against the gap rule and random routing. Shuffle the proposed signal within similar gap ranges. If shuffled routing ties the original, drop the claim about that signal even if both beat random routing. Report recall and total latency including the routing decision.
