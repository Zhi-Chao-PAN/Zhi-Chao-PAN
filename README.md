# ZhiChao Pan

[简体中文](README.zh-CN.md) · [Portfolio](https://www.panzhichao.com) · [Research PDF](https://github.com/Zhi-Chao-PAN/personal-website/blob/e8fc7546eeab074ef29dba272668ab4b68e27293/public/evidence/autoresearch-v16-project-portfolio-pan-zhichao.pdf)

I build AI tools that help people trace answers back to evidence. I study computer science at Yangzhou University Guangling College and plan to pursue graduate study in AI.

I define the requirements, make design decisions and review the results. I use AI tools for implementation, testing and analysis.

## Would you ship the new model?

Both versions pass **one of two checks**. These are synthetic answers from my [LLM Evaluation Playbook](https://github.com/Zhi-Chao-PAN/llm-evaluation-playbook/tree/c9ead6ab8c76fe3e97de27f76ef91a477cbf7c58). Allow 2% error in monthly recurring revenue (MRR) and half a percentage point (pp) in churn impact.

| Run | MRR (USD) | Churn (pp) |
| --- | ---: | ---: |
| Target | 4,817,500 | 5.97 |
| Before | 4,830,000 | 6.48 |
| After | 5,100,000 | 5.80 |

<details>
<summary><strong>See which answer regressed and run the check</strong></summary>

I would hold this release. The new revenue answer exceeds the upper bound of **4,913,850 USD**. The previous churn answer missed the tolerance by just 0.01 pp and the new one passes. The unchanged score hides both changes.

From the linked Playbook revision, run this in the repository root with Python 3.9+ and a POSIX shell. It uses the standard library and the included examples.

```sh
ex=examples
ex=$ex/synthetic-saas-analysis
python3 tools/audit_runs.py \
  "$ex/tolerances_judge.json" \
  "$ex/baseline_judge.jsonl" \
  "$ex/candidate_judge.jsonl" \
  --seed qa
```

Expect exit code `1`, one regression and one improvement. [Inspect the rules](https://github.com/Zhi-Chao-PAN/llm-evaluation-playbook/blob/c9ead6ab8c76fe3e97de27f76ef91a477cbf7c58/examples/synthetic-saas-analysis/tolerances_judge.json) or [send the pair through blind review](https://github.com/Zhi-Chao-PAN/llm-evaluation-playbook/blob/c9ead6ab8c76fe3e97de27f76ef91a477cbf7c58/docs/08-run-audit.md).

</details>

## What happens after a review?

| Project | A way to try it |
| --- | --- |
| [ModelEval Studio](https://github.com/Zhi-Chao-PAN/model-eval-studio/tree/c1cb470985c376c3159cbb0e4c1c7e1941fe473a) | Revise one assessment and compare the original report with the new export in the [reviewer walkthrough](https://github.com/Zhi-Chao-PAN/model-eval-studio/blob/c1cb470985c376c3159cbb0e4c1c7e1941fe473a/docs/reviewer-journey.md). |
| [LaunchLens AI](https://github.com/Zhi-Chao-PAN/launchlens-ai/tree/648c1ebd4b8ea80102a52f81b90968cc7a194bbb) | Compare a product assumption with a customer observation. See which decision needs another look in the [sample workspace](https://github.com/Zhi-Chao-PAN/launchlens-ai/blob/648c1ebd4b8ea80102a52f81b90968cc7a194bbb/docs/evidence-review.png). |
| [LaunchLens Research Studio](https://github.com/Zhi-Chao-PAN/launchlens-research-studio/tree/5f58c484d56f6c4ec7591bb9ec6c43b69130b568) | Export a report, inspect the excerpts behind a claim and keep a follow-up note locally. [First trial](https://github.com/Zhi-Chao-PAN/launchlens-research-studio/blob/5f58c484d56f6c4ec7591bb9ec6c43b69130b568/docs/TRIAL_GUIDE.md). |

## Did the agent beat a fixed search?

[Research Agent Bench](https://github.com/Zhi-Chao-PAN/research-agent-bench/tree/3a72a4326b647d63a2026b1a2aa4f47fda80e482) gives an agent six development calls to tune a retrieval system. I compared the archived rankings **query by query** on NFCorpus. The earlier run gained 0.001581 mean nDCG@10 over the six-point preset. The paired 95% bootstrap interval crosses zero.

![Earlier run vs preset, 323 queries. 59 wins, 208 ties, 56 losses. Mean difference +0.001581 and 95% interval from −0.002687 to +0.005901.](figures/paired-en.svg)

In the separate [r2 experiment](https://github.com/Zhi-Chao-PAN/research-agent-bench/releases/tag/reviewer-snapshot-2026-09-23-r2), all three new trajectories selected the **same** ranking. It scored **0.307044** against **0.307294** for the preset. That gives one distinct outcome. The public test split had already been explored, so the result is exploratory.

[323 paired scores](https://github.com/Zhi-Chao-PAN/research-agent-bench/blob/3a72a4326b647d63a2026b1a2aa4f47fda80e482/results/paired_agent_preset6_per_query.csv) · [Method and limits](https://github.com/Zhi-Chao-PAN/research-agent-bench/blob/3a72a4326b647d63a2026b1a2aa4f47fda80e482/METHOD_NOTE_EN.md) · [My workflow record](https://github.com/Zhi-Chao-PAN/personal-website/blob/e8fc7546eeab074ef29dba272668ab4b68e27293/public/evidence/autoresearch-v16-formal-workflow-summary.json) · [Evidence case](https://www.panzhichao.com/projects/autoresearch-evidence-pack)

<details>
<summary><strong>Four more experiments and what to look for</strong></summary>

- [LoRA robustness](https://github.com/Zhi-Chao-PAN/lora-robustness-reproduction/tree/c37a6de0271db7290688c9aaa1b6571d750a49ba) compares matched seeds after a tokenizer correction. Inspect the [fixed evidence](https://github.com/Zhi-Chao-PAN/lora-robustness-reproduction/releases/tag/reviewer-snapshot-2026-09-23) and [leave-one-seed-out analysis](https://github.com/Zhi-Chao-PAN/lora-robustness-reproduction/blob/c37a6de0271db7290688c9aaa1b6571d750a49ba/compare_public.py). Small differences can change sign.
- [Battery capacity reconstruction](https://github.com/Zhi-Chao-PAN/safety-critical-battery-prognostics/tree/81859258f06207a5d905f8ea0782d4927b286a5b) tests sensitivity to initialization and shared monotonic postprocessing. Observed capacity is an input, so these results cover reconstruction and denoising.
- [Structure-aware RAG](https://github.com/Zhi-Chao-PAN/structure-aware-rag-empirical/tree/a408eb6066871d95f12a19c2f9be93c6d2be6b4b) asks whether a number came from the right row and column. Try the synthetic table where the same value appears twice.
- [LangGraph Financial Swarm](https://github.com/Zhi-Chao-PAN/LangGraph-Financial-Swarm/tree/a54718da5544546391e5fa6c221b37398c7cf73d) reconciles multi-year synthetic statements with the retrieved evidence, charts and exported CSV.

</details>

<details>
<summary><strong>Five engineering projects for running and reviewing tools</strong></summary>

- [AI CLI Orchestrator](https://github.com/Zhi-Chao-PAN/ai-cli-orchestrator/tree/102f7894b23acc5b5421bddb62679ee1560497bd) lets a Windows operator review the worker selection and stop a run if the plan changes.
- [Agent Shared Resources](https://github.com/Zhi-Chao-PAN/agent-shared-resources/blob/bddea4254dff17fb5d846bdfd40d785b04da180b/docs/trial.md) previews updates and rollbacks across clients. Its local trial uses temporary settings.
- [Codex ZCode Remote Relay](https://github.com/Zhi-Chao-PAN/codex-zcode-remote-relay/tree/4eed1c40cedd4be395bae1e9e90ee938265e74aa) checks handoffs, missing results and human acceptance records with a read-only audit.
- [Lancer fork](https://github.com/Zhi-Chao-PAN/lancer/blob/09308a8b668a90da082175c458520c6bef71ea4c/scripts/verify-public-source.mjs) checks an exported source tree against a separately saved manifest hash.
- [Personal website](https://github.com/Zhi-Chao-PAN/personal-website/tree/e8fc7546eeab074ef29dba272668ab4b68e27293) brings the case studies and an interactive tolerance example into one bilingual portfolio.

</details>

---

Code links point to reviewed commits from December 2026. Live sites and default branches may differ.
