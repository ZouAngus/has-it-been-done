![Has It Been Done? — A Codex research skill](docs/assets/cover.svg)

<p align="center">
  <strong>English</strong> · <a href="README.zh-CN.md">简体中文</a>
  &nbsp;&nbsp; | &nbsp;&nbsp;
  <a href="#install">Install</a> · <a href="#try-it">Try it</a> · <a href="#example-verdict">Example verdict</a> · <a href="#how-it-checks">How it checks</a>
</p>

**Has someone already tried your research idea under a different name?** Give Codex a rough idea or point it to your project notes. This skill traces the closest papers and implementations, separates what is already known from what remains uncertain, and proposes one experiment that could change your mind.

> **What you get**
>
> A recommendation to proceed, narrow the claim or stop. It comes with the strongest counterexamples, links to the evidence, a fair comparison and a record of what the search missed.

## Install

**From Codex** · Paste this into a chat with access to the repository.

```text
$skill-installer Install https://github.com/ZouAngus/has-it-been-done/tree/main/skills/has-it-been-done as a user skill for all projects.
```

**From a terminal** · You need Git and read access. For a private repository, sign in to GitHub through your Git client first. If you already have a checkout, open its root and skip the clone.

```sh
git clone https://github.com/ZouAngus/has-it-been-done.git
cd has-it-been-done
```

Choose your shell. These commands copy only the [skill directory](skills/has-it-been-done/) and preserve an existing installation.

<details>
<summary><strong>Windows · PowerShell</strong></summary>

```powershell
$root = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
$target = Join-Path $root 'skills/has-it-been-done'
if (Test-Path -LiteralPath $target) { throw "Already installed at $target" }
New-Item -ItemType Directory -Force -Path (Split-Path $target) | Out-Null
Copy-Item -Recurse -LiteralPath './skills/has-it-been-done' -Destination $target -ErrorAction Stop
Get-Item (Join-Path $target 'SKILL.md')
```

</details>

<details>
<summary><strong>macOS / Linux · Bash</strong></summary>

```bash
target="${CODEX_HOME:-$HOME/.codex}/skills/has-it-been-done"
if [ -e "$target" ] || [ -L "$target" ]; then
  echo "Already installed at $target"
else
  mkdir -p "$(dirname "$target")" &&
    cp -R ./skills/has-it-been-done "$target" &&
    ls "$target/SKILL.md"
fi
```

</details>

Open a new Codex chat and type `$has-it-been-done`. If the skill does not appear, restart Codex and check for `skills/has-it-been-done/SKILL.md` under `$CODEX_HOME` (default `~/.codex`).

## Try it

**Start with a question.** One example of the behavior you want is enough.

```text
$has-it-been-done I want to rerank search results with a large model only
when the top two scores are close. Who has already tried this? Check recent
code releases and older papers. What would still be worth testing?
```

**Start with a project.** Give the skill your baseline, constraints and any results you already have.

```text
$has-it-been-done Read our project notes and latest baseline results.
Find the strongest competing method and inspect its code. If we had all
its capabilities, what would still fail? Suggest one test without running it.
```

## Example verdict

*Fictional walkthrough. The numbers illustrate a decision rule.*

Suppose you can afford to rerank 100 of every 1,000 queries. You propose training a model to choose those 100. A previous system already selects the 100 queries with the smallest gap between the top two scores.

| Question | Decision |
| --- | --- |
| Has selective reranking been done? | **Yes, in this example.** The score-gap rule already chooses which requests get extra computation. |
| What might be new? | A learned selector could catch errors even when the leading result looks convincing. |
| What would settle it? | On the same held-out queries, compare the learned selector, the gap rule and random selection. Give each 100 calls and identical candidates. Measure top-result accuracy and total latency. |
| When should we stop? | If the learned selector only beats random selection and ties the gap rule, drop the claim that learning improves selection. |

A real check links each material finding to the source and identifies which code paths were inspected. The skill proposes the experiment and leaves execution to you unless you authorize it.

## How it checks

| Step | What Codex checks |
| --- | --- |
| **1 · Define the claim** | Fix the input, expected decision, baseline and cost. Separate the task, mechanism, supervision and evaluation claims. |
| **2 · Search twice** | Cover the past month up to the check time, then search older work without a date limit. Try synonyms, neighboring fields and citations. You can specify a different window. |
| **3 · Read the originals** | Check the method, appendix and evaluation against the claim. Distinguish the first public version, later revisions and publication. |
| **4 · Trace the code** | Search new repositories and recent pushes separately. Follow the caller, configuration and implementation. Record code, weights, data and reproduction status separately. |
| **5 · Compare the closest work** | Ask what each system already does. Then imagine combining all documented capabilities and identify the remaining failure. Keep that combination hypothetical unless someone built it. |
| **6 · Design a fair test** | Pick a strong simple baseline and a control that changes only the factor under study. Check the labels and budget. Specify which result would overturn the claim. |

**Sources depend on the field and access.** Typical starting points include arXiv, OpenReview, Crossref, OpenAlex, Semantic Scholar and official proceedings for papers, plus GitHub, Hugging Face, GitLab and authors’ project pages for implementations.

**Read the verdict carefully.** Each claim gets one of five labels — directly covered, partly covered, adjacent, no direct match found in scope, or unresolved. A search can miss work. Failed requests and inaccessible sources count as gaps. Use public technical terms for external searches and keep confidential material local.

## Inside the repository

| File | Purpose |
| --- | --- |
| [SKILL.md](skills/has-it-been-done/SKILL.md) | Instructions and decision criteria |
| [Search procedure](skills/has-it-been-done/references/search.md) | Query examples, source checks and search log format |
| [GitHub helper](skills/has-it-been-done/scripts/github_sweep.py) | Optional repository search with pagination, deduplication and incomplete-result flags |
| [Offline tests](tests/test_github_sweep.py) | Checks for date boundaries, overlapping pages and rate limits |

The skill uses Codex’s available search tools. Only the optional helper needs Python 3.10+ and it uses the standard library. It searches GitHub repository names and descriptions. Inspect source files separately. Run the helper tests from the repository root with `python -B -m unittest discover -s tests -v`.
