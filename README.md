# Has It Been Done?

**有没有人已经做过我的研究 idea？** A Codex skill that checks a research claim against papers, source code and simpler explanations before you spend time running experiments.

```text
$has-it-been-done 我想让检索系统只在两个候选得分接近时调用大模型重排。
查最近一个月的论文和开源代码，也追溯早期工作。这个想法还剩什么贡献？
```

```text
$has-it-been-done Has anyone already built this? Read the current project notes,
check the closest papers and implementations, and suggest one test that could
make us drop the idea. Do not run experiments.
```

## What you get

- **A decision for each claim.** Which part already exists, which part only resembles prior work, and where the evidence runs out.
- **The strongest competitors.** A short comparison linked to original methods and source paths. A project page, a checkpoint and an implemented pipeline count as different evidence.
- **One decisive test.** A fair baseline, a matched control, the required data and an explicit reason to stop.
- **Search coverage.** The time window, queries, inspected sources and limitations. A negative search cannot establish priority.

For example, a hypothetical learned router might beat random routing while tying a simple score threshold. In that case the result supports selective computation, but gives no evidence that learning the router helped.

## Install in Codex

Clone the repository. Copy only [skills/has-it-been-done](skills/has-it-been-done) into the user skills directory. The following commands assume a fresh install from the repository root.

**PowerShell**

```powershell
$root = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
$target = Join-Path $root 'skills/has-it-been-done'
if (Test-Path -LiteralPath $target) { throw 'Skill already exists' }
New-Item -ItemType Directory -Force -Path (Split-Path $target) | Out-Null
Copy-Item -Recurse -LiteralPath './skills/has-it-been-done' -Destination $target
```

**macOS or Linux**

```sh
target="${CODEX_HOME:-$HOME/.codex}/skills/has-it-been-done"
mkdir -p "$(dirname "$target")" && test ! -e "$target" && cp -R skills/has-it-been-done "$target"
```

Start a new Codex conversation and type `$has-it-been-done`. Give it an idea or point it to the project notes. The skill uses the host's search tools. Access to individual indexes may vary.

## How it works

[SKILL.md](skills/has-it-been-done/SKILL.md) defines the decisions. The [search procedure](skills/has-it-been-done/references/search.md) covers the recent and historical passes, source inspection, query examples and evidence log. Its optional [Python helper](skills/has-it-been-done/scripts/github_sweep.py) queries public GitHub repository metadata for both creation and latest push, with pagination, deduplication and incomplete-result flags. It requires Python 3.10+ and no third-party dependencies.

Only use public search terms. The skill does not need private project uploads, paid services or experiment execution.

Run offline helper tests from this directory with `python -B -m unittest discover -s tests -v`.
