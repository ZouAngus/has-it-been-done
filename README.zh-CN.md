![Has It Been Done? — Codex 研究查新技能](docs/assets/cover.svg)

<p align="center">
  <a href="README.md">English</a> · <strong>简体中文</strong>
  &nbsp;&nbsp; | &nbsp;&nbsp;
  <a href="#安装">安装</a> · <a href="#使用方法">使用方法</a> · <a href="#示例结论">示例结论</a> · <a href="#检查流程">检查流程</a>
</p>

**我的研究想法，会不会早就有人换个名字做过了？** 把想法用一两句话告诉 Codex，或者让它读当前项目的笔记。这个技能会查论文、追到具体实现，帮你分清哪些贡献已有先例、哪些问题仍有研究价值，以及用什么实验能最快做出判断。

> **你会得到什么？**
>
> 先给出建议，说明该继续、缩小主张，还是停止这个方向。再列出最有力的反例、原文和代码链接、一个公平的对照实验，以及本次检索有哪些遗漏。

## 安装

**直接让 Codex 安装**。在有权访问该仓库的 Codex 对话中粘贴下面这句。

```text
$skill-installer 请将 https://github.com/ZouAngus/has-it-been-done/tree/main/skills/has-it-been-done 安装到用户级技能目录，供所有项目使用。
```

**也可以手动安装**。需要 Git 和仓库读取权限。访问私有仓库时，先在 Git 客户端登录有权限的 GitHub 账号。已有本地仓库的话，直接进入仓库根目录，跳过克隆步骤。

```sh
git clone https://github.com/ZouAngus/has-it-been-done.git
cd has-it-been-done
```

按系统选择一组命令。它们只复制[技能目录](skills/has-it-been-done/)，并保留已经存在的安装。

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

新开一个 Codex 对话，输入 `$has-it-been-done`。如果没有出现，重启 Codex，并检查 `$CODEX_HOME` 下是否有 `skills/has-it-been-done/SKILL.md`。默认的 `$CODEX_HOME` 是 `~/.codex`。

## 使用方法

**只有一个初步想法时**，说清楚你希望模型在什么情况下做什么。

```text
$has-it-been-done 我想在搜索结果前两名分数接近时，才调用大模型重新排序。
有没有人做过？查一下最近一个月发布的代码，也追溯早期论文。
如果已经有人做了，还有什么值得验证？
```

**项目已经在推进时**，可以让它结合已有的基线、限制条件和实验结果判断。

```text
$has-it-been-done 读一下项目笔记和最新的基线结果。
找出最强竞品，核对它的实际代码。假设我们具备它的全部能力，
还会在哪些情况下失败？设计一个能决定方向去留的实验，先别跑。
```

## 示例结论

*下面是虚构案例，数字仅用来说明如何设置公平的对照。*

假设每 1,000 次搜索只够调用 100 次大模型。你打算训练一个模型，挑出最值得重新排序的 100 次搜索。检索时发现，已有系统会直接挑出前两名分差最小的 100 次。

| 你想知道的事 | 技能会怎样判断 |
| --- | --- |
| 有人做过按需重排吗？ | **这个例子里已经有人做过。** 直接看分差就能决定把计算预算用在哪些请求上。 |
| 还剩下什么研究问题？ | 当前两名分差很大、第一名看起来很可靠时，学习出来的选择器能否识别其中的错误？ |
| 怎样公平地比较？ | 用同一批没参与训练的查询和相同的候选结果，比较学习选择、按分差选择和随机选择。每种方法都只能调用 100 次大模型，统计第一名正确率和端到端耗时。 |
| 什么结果说明该放弃？ | 如果学习选择只赢了随机选择，却和分差规则打平，就撤回“训练选择器带来了额外收益”这个主张。 |

真正查新时，技能会为影响结论的判断附上出处，说明核对过哪些源码。默认只设计实验，得到授权后才执行。

## 检查流程

| 步骤 | 具体检查什么 |
| --- | --- |
| **1 · 拆解研究主张** | 明确输入、预期决策、现有基线和成本。分别判断任务、方法、监督信号和评测方式有什么新意。 |
| **2 · 近期和历史分开查** | 默认先查最近一个月，截止到实际检索时刻。再取消日期限制，用同义词、相邻领域的术语和引用关系追溯早期工作。也可以指定时间范围。 |
| **3 · 回到论文原文** | 核对方法、附录和评测条件，区分首个公开版本、后续修订和正式发表。 |
| **4 · 沿着代码看实现** | 分别查新建仓库和近期有推送的仓库，从调用入口追到配置和执行逻辑。分别确认源码、权重、数据是否可用，以及是否实际复现过。 |
| **5 · 判断还剩什么贡献** | 先看每个竞品单独做到了什么，再假设能组合所有已证实的能力，看还有什么问题解决不了。如果没有完整实现，明确标为假设。 |
| **6 · 设计能推翻结论的实验** | 找出最强的简单规则，设计只改变关键因素的对照。核对标注和预算是否够用，提前说明什么结果会推翻原来的解释。 |

**检索平台取决于领域和访问权限。** 论文常从 arXiv、OpenReview、Crossref、OpenAlex、Semantic Scholar 和会议官方论文集查起。实现则会查 GitHub、Hugging Face、GitLab 和作者项目页等。

**怎样理解查新结论？** 每条主张分别标为「已有直接先例」「部分重合」「相邻工作」「本次范围内未发现直接先例」或「证据不足」。没搜到不能证明全球首创。接口限流、原文不可访问等情况会列为检索缺口。对外查询使用公开技术术语，未公开的研究细节留在本地。

## 仓库结构

| 文件 | 用途 |
| --- | --- |
| [SKILL.md](skills/has-it-been-done/SKILL.md) | 技能入口和判断标准 |
| [检索指南](skills/has-it-been-done/references/search.md) | 检索式示例、原始来源核验和记录格式 |
| [GitHub 检索脚本](skills/has-it-been-done/scripts/github_sweep.py) | 可选工具，处理分页、仓库去重和检索不完整的情况 |
| [离线测试](tests/test_github_sweep.py) | 检查时间边界、跨页重复和限流处理 |

技能使用 Codex 当前可用的搜索工具。只有可选脚本需要 Python 3.10 或更高版本，无需第三方依赖。脚本只搜索 GitHub 仓库名称和描述，源码需另行核对。在仓库根目录运行 `python -B -m unittest discover -s tests -v` 即可执行脚本测试。
