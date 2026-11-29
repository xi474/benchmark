# GLM-5.3 low · 七套配置 U59 总账（新版 LATTE）

报告入口：[三模型总账索引](总账报告入口-20261129.md) · [GitHub 在线版](https://github.com/xi474/benchmark/blob/release/results/upstream59-deepseek-latte-dshsp-nanobotsp-summary-20261129/GLM53-low-U59-%E4%B8%83Harness%E7%BB%9F%E4%B8%80%E6%80%BB%E8%B4%A6-20261127%281%29.md)。

更新日期：2026-11-29。每个配置覆盖同一批 59 题。GLM-5.3，thinking enabled、reasoning_effort low。LATTE 主表使用修复交接 v2 的最新技术补跑；旧 5 轮与 20 轮成绩在历史节保留，主比较共七套配置。

| Harness | Reward /138 | 正式公开通过 | Strict | API /803 | 完整 E2E 均值 / 中位数 秒 | 估算模型费用 CNY |
|---|---:|---:|---:|---:|---:|---:|
| DSH | 106.018540 | 52/59 | 43/59（72.88%） | 698/803（86.92%） | 406.38 / 315.93 | 94.5863 |
| Codex＋SP | 97.361365 | 58/59 | 34/59（57.63%） | 706/803（87.92%） | 359.56 / 328.05 | 178.7404 |
| LangGraph | 96.953220 | 52/59 | 37/59（62.71%） | 678/803（84.43%） | 329.31 / 302.31 | 55.0187 |
| Nanobot | 95.461247 | 50/59 | 39/59（66.10%） | 677/803（84.31%） | 382.02 / 362.00 | 102.9214 |
| Codex | 84.230884 | 47/59 | 32/59（54.24%） | 599/803（74.60%） | 345.11 / 337.73 | 100.6090 |
| LATTE 修复交接 v2（最新补跑） | 79.094375 | 49/59 | 23/59（38.98%） | 561/803（69.86%） | 1193.30 / 890.44 | 194.7701 |
| OpenCode | 43.333333 | 20/59 | 18/59（30.51%） | 220/803（27.40%） | 218.63 / 206.85 | 34.7304 |

DSH 的 reward 与严格通过数最高；Codex CLI＋SP 的 API 通过数最高。新版 LATTE 的 reward 排第 6、API 和严格通过数也排第 6，平均 E2E 与模型费用为七套最高。

与仓库 Codex 结果相比，Codex CLI＋SP 的 reward 增加 13.130481，严格通过增加 2 题，API 增加 107 项。平均 E2E 增加 4.19%，冻结费率估算费用增加 77.66%。这两套计时入口仍有差异。

## Token 与输入缓存

| Harness | 输入 token | 输出 token | 总 token | 命中输入 token | API 报告的输入缓存命中率 | 已结算请求 |
|---|---:|---:|---:|---:|---:|---:|
| DSH | 27,624,041 | 1,081,201 | 28,705,242 | 26,113,280 | 94.53% | 1,263 |
| Codex＋SP | 55,768,605 | 1,314,650 | 57,083,255 | 50,703,104 | 90.92% | 2,119 |
| LangGraph | 12,327,381 | 707,483 | 13,034,864 | 10,568,320 | 85.73% | 1,795 |
| Nanobot | 34,650,145 | 914,419 | 35,564,564 | 33,313,920 | 96.14% | 1,594 |
| Codex | 34,638,325 | 792,380 | 35,430,705 | 33,114,048 | 95.60% | 1,335 |
| LATTE 修复交接 v2（最新补跑） | 29,891,717 | 1,417,039 | 31,308,756 | 14,006,784 | 46.86% | 6,717 |
| OpenCode | 8,273,476 | 510,290 | 8,783,766 | 7,624,256 | 92.15% | 610 |

输入缓存命中率按 API usage 的命中输入 token 除以输入 token 计算，属于服务端公开 usage 口径。

## 子Agent与并行证据

| Harness | 动态子会话任务 | 子会话总数 | 固定队友任务 | 固定队友角色总数 | 工具执行重叠任务 | 模型请求重叠任务 |
|---|---:|---:|---:|---:|---:|---:|
| DSH | 0/59 | 0 | 0/59 | — | 47/59 | 未汇总 |
| Codex CLI＋SP | 33/59 | 110 | 0/59 | — | 未汇总 | 33/59 |
| LangGraph | 59/59 | 187 | 0/59 | — | 25/59 | 未汇总 |
| Nanobot | 0/59 | 0 | 0/59 | — | 0/59 | 未汇总 |
| Codex | 0/59 | 0 | 0/59 | — | 未知 | 未汇总 |
| OpenCode | 0/59 | 0 | 0/59 | — | 2/59 | 未汇总 |
| LATTE 修复交接 v2（最新补跑） | 未单独观测 | 未单独观测 | 59/59 | 172 | 未汇总 | 未汇总 |

Codex CLI＋SP在33题创建语义子会话，共110个；33题有同题模型请求的正时长重叠。模型请求重叠不等于工具执行重叠，不能与DSH的47题工具重叠直接合并为同一种并行率。新版 LATTE 的 172 是 59 题实际出现任务回合的固定 Worker 角色数之和，单题角色不跨题去重；动态父子会话另需原生 parent/session 证据。

## 版本、补跑与统计口径

- 原生五套和 Codex CLI＋SP 使用原报告登记的 [GLM 结果](https://github.com/xi474/benchmark/blob/release/results/upstream59-v21-glm53-low-20261127/summary-with-codex-sp.json)。本次主表对 LATTE 使用 59 个最新正式评分的独立题位，其中换入 21 次技术补跑，再为 C058 独立补跑一次。
- Reward 均按 `delivery-bonus-50-v1` 逐题核对，总满分 138。API 用例分母 803；严格通过率以 59 题计算，登记核心检查通过率另含接口、产物和一次公开检查。
- LATTE 沿用任务图与调度，使用 30 轮规划、100 轮执行、3 个预配置 Worker；已接入工具错误与公开检查反馈、空图降级、交付核验与停滞交回。实际 Worker 活动按 trace 记录。协议工具封装和单题输出保护按补跑版本登记，因此本组包含版本化恢复。
- LATTE 原 59 题合并为 API 409/803、15/59 严格通过、reward 54.610741/138。21 道技术补跑和 C058 收尾后更新为 **561/803、23/59、79.094375/138**。其中 9 个选定试次带 Agent 非零退出，2 个带 Agent 超时，正式分数照常计入；原 MP10 的一笔未知用量沿用。
- C058 原模型诊断脚本循环打印，适配层完整捕获输出使容器达到 3 GiB，Agent 退出 137。限制工具输出缓冲后独立补跑，峰值约 136 MiB，第 50 轮正常收尾，API 仍为 1/9，reward 仍为 0.346154/3。该补跑改善了基础设施收尾，业务评分持平。
- 六套 Harbor 运行的完整 E2E 从 started_at 至 finished_at，含环境、Agent、归档和评分；Codex CLI＋SP 从单题工作区准备至 Actor、请求排空和独立评分结束。LATTE 运行负载与原生五套也不相同。
- 费用按命中输入 CNY 2/M、未命中输入 CNY 8/M、输出 CNY 28/M 估算，推理 token 已含在输出中。LATTE 选定 59 题为 CNY 194.770124；包括被替换旧试次的所有历史已结算用量估算合计 CNY 210.542264，另保留原 MP10 未知用量。主表选定试次未知用量为 0。

## LATTE 旧版历史值

| 配置 | Reward /138 | Strict | API /803 | 完整 E2E 均值 / 中位数 秒 | 估算费用 CNY |
|---|---:|---:|---:|---:|---:|
| LATTE 适配版 · 5 轮 | 39.375864 | 10/59 | 341/803 | 609.82 / 609.99 | 182.5303 |
| LATTE 适配版 · 20 轮 | 24.638277 | 6/59 | 193/803 | 596.61 / 601.24 | 230.7082 |

两行用于记录旧版本。新版同时涉及规划、工具协议、反馈与恢复，表间差异包含这些共同变化。

## 完整数据与来源

- [新版 LATTE 三模型报告](https://github.com/xi474/benchmark/blob/release/results/upstream59-v4pro-latte-repair-handoff-v2-20261128/README.md) · [177 个选定题位](https://github.com/xi474/benchmark/blob/release/results/upstream59-v4pro-latte-repair-handoff-v2-20261128/three-model-cells.csv) · [GLM 补跑前后及历史账本](https://github.com/xi474/benchmark/blob/release/results/upstream59-v4pro-latte-repair-handoff-v2-20261128/glm-qwen-attempt-history.json)。
- [原七套结果与 Codex＋SP](https://github.com/xi474/benchmark/blob/release/results/upstream59-v21-glm53-low-20261127/WITH-CODEX-SP.md) · [原 413 格](https://github.com/xi474/benchmark/blob/release/results/upstream59-v21-glm53-low-20261127/matrix-413.json) · [Codex＋SP 59 题原件](https://github.com/xi474/benchmark/blob/release/results/upstream59-v21-glm53-low-20261127/codex-sp-results59.json)。
- [本次重算数据](报告数据-20261129/更新数据.json) · [已有逐题来源的核验 CSV](报告数据-20261129/逐题核验.csv) · [本地原报告备份](<报告数据-20261129/原报告/GLM53-low-U59-七Harness统一总账-20261127(1).md>)。

本次仅离线更新已有结果及费用口径。DSH＋SP 与 Nanobot＋SP 的 DeepSeek 新结果已补入同目录的 DeepSeek 总账。
