# 潘志超

[English](README.md) · [个人网站](https://www.panzhichao.com/zh) · [研究作品集 PDF](https://github.com/Zhi-Chao-PAN/personal-website/blob/e8fc7546eeab074ef29dba272668ab4b68e27293/public/evidence/autoresearch-v16-project-portfolio-pan-zhichao.pdf)

我在扬州大学广陵学院读计算机科学与技术，计划攻读人工智能方向的硕士。做 AI 产品时，我关心用户能否查出一个答案的依据，在证据变化时重新做判断。

我负责梳理需求、选择方案和验收结果，借助 AI 工具完成开发、测试与分析。

## 你会发布这个新模型吗？

两道题，新旧版本都只答对了**一道**。以下数据来自我在 [LLM Evaluation Playbook](https://github.com/Zhi-Chao-PAN/llm-evaluation-playbook/tree/c9ead6ab8c76fe3e97de27f76ef91a477cbf7c58) 中使用的虚构案例。月度经常性收入（美元）允许有 2% 的误差，流失率影响允许相差 0.5 个百分点。

| 版本 | 月收入 | 流失影响（百分点） |
| --- | ---: | ---: |
| 参考值 | 4,817,500 | 5.97 |
| 旧版 | 4,830,000 | 6.48 |
| 新版 | 5,100,000 | 5.80 |

<details>
<summary><strong>查看退步的是哪一题，自己跑一遍</strong></summary>

我会暂缓发布。新版收入估算超过了 **4,913,850 美元**的容许上限。流失率那一题，旧版仅超出容许范围 0.01 个百分点，新版已答对。只看总分会同时错过这两处变化。

在上方链接对应的 Playbook 仓库根目录，使用 Python 3.9 或更高版本和 POSIX shell 执行下列命令。只需标准库和仓库自带的样例。

```sh
ex=examples
ex=$ex/synthetic-saas-analysis
python3 tools/audit_runs.py \
  "$ex/tolerances_judge.json" \
  "$ex/baseline_judge.jsonl" \
  "$ex/candidate_judge.jsonl" \
  --seed qa
```

预期退出码为 `1`，一题退步，一题改善。可继续[查看判定规则](https://github.com/Zhi-Chao-PAN/llm-evaluation-playbook/blob/c9ead6ab8c76fe3e97de27f76ef91a477cbf7c58/examples/synthetic-saas-analysis/tolerances_judge.json)，或[对这两题做盲审](https://github.com/Zhi-Chao-PAN/llm-evaluation-playbook/blob/c9ead6ab8c76fe3e97de27f76ef91a477cbf7c58/docs/08-run-audit.md)。

</details>

## 复核之后，如何跟进？

| 项目 | 可以动手试的流程 |
| --- | --- |
| [ModelEval Studio](https://github.com/Zhi-Chao-PAN/model-eval-studio/tree/c1cb470985c376c3159cbb0e4c1c7e1941fe473a) | 按[评审操作指南](https://github.com/Zhi-Chao-PAN/model-eval-studio/blob/c1cb470985c376c3159cbb0e4c1c7e1941fe473a/docs/reviewer-journey.md)修订一条评价，分别导出旧版和新版报告，核对改动依据。 |
| [LaunchLens AI](https://github.com/Zhi-Chao-PAN/launchlens-ai/tree/648c1ebd4b8ea80102a52f81b90968cc7a194bbb) | 将产品假设和一条用户反馈放在一起，看看[演示工作区](https://github.com/Zhi-Chao-PAN/launchlens-ai/blob/648c1ebd4b8ea80102a52f81b90968cc7a194bbb/docs/evidence-review.png)里哪项决策值得重审。 |
| [LaunchLens Research Studio](https://github.com/Zhi-Chao-PAN/launchlens-research-studio/tree/5f58c484d56f6c4ec7591bb9ec6c43b69130b568) | 按[试用指南](https://github.com/Zhi-Chao-PAN/launchlens-research-studio/blob/5f58c484d56f6c4ec7591bb9ec6c43b69130b568/docs/TRIAL_GUIDE.md)导出报告，核对结论引用的原文，在本地记下追问。 |

## 智能体胜过预设搜索了吗？

[Research Agent Bench](https://github.com/Zhi-Chao-PAN/research-agent-bench/tree/3a72a4326b647d63a2026b1a2aa4f47fda80e482) 允许智能体用六次开发集反馈调整检索参数。我把已有的 NFCorpus 排名按查询逐条比较。早期这轮实验的平均 nDCG@10 比六点预设搜索高 0.001581，配对自助法得到的 95% 置信区间跨过了零。

![早期实验与预设搜索共比较 323 条查询。59 胜、208 平、56 负。均值差 +0.001581，95% 区间为 −0.002687 至 +0.005901。](figures/paired-zh.svg)

后续的 [r2 实验](https://github.com/Zhi-Chao-PAN/research-agent-bench/releases/tag/reviewer-snapshot-2026-09-23-r2)有三条新增轨迹，但它们选出了**完全相同的排序**，只能计作一种结果。这一排序得分 **0.307044**，低于预设的 **0.307294**。这份公开测试集此前已被分析过，结论仅供探索。

[323 条配对分数](https://github.com/Zhi-Chao-PAN/research-agent-bench/blob/3a72a4326b647d63a2026b1a2aa4f47fda80e482/results/paired_agent_preset6_per_query.csv) · [方法与局限](https://github.com/Zhi-Chao-PAN/research-agent-bench/blob/3a72a4326b647d63a2026b1a2aa4f47fda80e482/METHOD_NOTE_EN.md) · [个人复验记录](https://github.com/Zhi-Chao-PAN/personal-website/blob/e8fc7546eeab074ef29dba272668ab4b68e27293/public/evidence/autoresearch-v16-formal-workflow-summary.json) · [证据与操作分工](https://www.panzhichao.com/zh/projects/autoresearch-evidence-pack)

<details>
<summary><strong>另外四个实验，分别能验证什么？</strong></summary>

- [LoRA 鲁棒性](https://github.com/Zhi-Chao-PAN/lora-robustness-reproduction/tree/c37a6de0271db7290688c9aaa1b6571d750a49ba)修正分词输入后，按相同随机种子做配对比较。可以对照[固定证据包](https://github.com/Zhi-Chao-PAN/lora-robustness-reproduction/releases/tag/reviewer-snapshot-2026-09-23)和[逐个剔除种子的分析](https://github.com/Zhi-Chao-PAN/lora-robustness-reproduction/blob/c37a6de0271db7290688c9aaa1b6571d750a49ba/compare_public.py)，观察微小差值如何改变方向。
- [电池容量重建](https://github.com/Zhi-Chao-PAN/safety-critical-battery-prognostics/tree/81859258f06207a5d905f8ea0782d4927b286a5b)比较初始化和共同单调后处理对结果的影响。输入包含观测容量，结论只适用于重建和去噪。
- [结构化表格检索](https://github.com/Zhi-Chao-PAN/structure-aware-rag-empirical/tree/4a557b21054657d488c395cab4c812f9c8f07f10)用同一数值出现两次的合成表格，检查引用的行、列是否正确。
- [LangGraph Financial Swarm](https://github.com/Zhi-Chao-PAN/LangGraph-Financial-Swarm/tree/a54718da5544546391e5fa6c221b37398c7cf73d)把多年合成财报逐年对账，再核对检索依据、图表和导出的 CSV。

</details>

<details>
<summary><strong>五个工程项目，从工具执行到结果复核</strong></summary>

- [AI CLI Orchestrator](https://github.com/Zhi-Chao-PAN/ai-cli-orchestrator/tree/102f7894b23acc5b5421bddb62679ee1560497bd)让 Windows 用户先检查执行工具的选择，计划发生变化时可阻止执行。
- [Agent Shared Resources](https://github.com/Zhi-Chao-PAN/agent-shared-resources/blob/bddea4254dff17fb5d846bdfd40d785b04da180b/docs/trial.md)跨客户端预览更新和回滚，试用流程只操作临时配置。
- [Codex ZCode Remote Relay](https://github.com/Zhi-Chao-PAN/codex-zcode-remote-relay/tree/4eed1c40cedd4be395bae1e9e90ee938265e74aa)以只读方式核对任务交接、结果缺失和人工验收记录。
- [Lancer 个人派生仓库](https://github.com/Zhi-Chao-PAN/lancer/blob/d8b1242bfd752cbb10169d46a1c24832a2a803d7/scripts/verify-public-source.mjs)用独立保存的清单指纹核验导出的源码。
- [双语个人网站](https://github.com/Zhi-Chao-PAN/personal-website/tree/e8fc7546eeab074ef29dba272668ab4b68e27293)汇集了项目案例和可动手调整容差的交互示例。

</details>

---

代码链接固定在 2026 年 12 月复核过的提交，线上网站和默认分支可能有所不同。
