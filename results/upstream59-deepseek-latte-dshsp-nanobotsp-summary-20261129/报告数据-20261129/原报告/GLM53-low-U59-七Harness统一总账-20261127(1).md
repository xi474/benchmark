# GLM5.3 low 七套 Harness 的 U59 完整总账

每个配置覆盖同一批59题，模型均为GLM-5.3，thinking启用、reasoning_effort为low。七套Harness共八种配置：LATTE保留5轮和20轮两个配置。Harness名称列在Reward前，按Reward降序排列。

| Harness | Reward /138 | 公开通过 | 严格通过 | API acc /803 | E2E均值/中位数 秒 | 估算费用元 |
|---|---:|---:|---:|---:|---:|---:|
| DSH | 106.018540 | 52/59 | 43/59 | 698/803（86.92%） | 406.38 / 315.93 | 94.5863 |
| **Codex CLI＋SP** | 97.361365 | 58/59 | 34/59 | 706/803（87.92%） | 359.56 / 328.05 | 178.7404 |
| LangGraph | 96.953220 | 52/59 | 37/59 | 678/803（84.43%） | 329.31 / 302.31 | 55.0187 |
| Nanobot | 95.461247 | 50/59 | 39/59 | 677/803（84.31%） | 382.02 / 362.00 | 102.9214 |
| Codex | 84.230884 | 47/59 | 32/59 | 599/803（74.60%） | 345.11 / 337.73 | 100.6090 |
| OpenCode | 43.333333 | 20/59 | 18/59 | 220/803（27.40%） | 218.63 / 206.85 | 34.7304 |
| LATTE 适配版 · 5轮 | 39.375864 | 27/59 | 10/59 | 341/803（42.47%） | 609.82 / 609.99 | 182.5303 |
| LATTE 适配版 · 20轮 | 24.638277 | 15/59 | 6/59 | 193/803（24.03%） | 596.61 / 601.24 | 230.7082 |

Codex CLI＋SP的Reward排第2，API acc排第1，严格通过数排第4。DSH的Reward和严格通过数最高。

与仓库Codex结果相比，Codex CLI＋SP的Reward增加13.130481，严格通过增加2题，API增加107个用例（13.33个百分点）。所报平均E2E增加4.19%，冻结费率估算费用增加77.66%。

## Token与缓存

| Harness | 输入token | 输出token | 总token | 命中输入token | KV命中率 | 已结算请求 |
|---|---:|---:|---:|---:|---:|---:|
| DSH | 27,624,041 | 1,081,201 | 28,705,242 | 26,113,280 | 94.53% | 1,263 |
| Codex CLI＋SP | 55,768,605 | 1,314,650 | 57,083,255 | 50,703,104 | 90.92% | 2,119 |
| LangGraph | 12,327,381 | 707,483 | 13,034,864 | 10,568,320 | 85.73% | 1,795 |
| Nanobot | 34,650,145 | 914,419 | 35,564,564 | 33,313,920 | 96.14% | 1,594 |
| Codex | 34,638,325 | 792,380 | 35,430,705 | 33,114,048 | 95.60% | 1,335 |
| OpenCode | 8,273,476 | 510,290 | 8,783,766 | 7,624,256 | 92.15% | 610 |
| LATTE 适配版 · 5轮 | 27,107,971 | 1,201,660 | 28,309,631 | 11,329,984 | 41.80% | 6,472 |
| LATTE 适配版 · 20轮 | 35,552,495 | 1,361,578 | 36,914,073 | 15,305,984 | 43.05% | 8,909 |

## 子Agent与并行证据

| Harness | 动态子会话任务 | 子会话总数 | 固定队友任务 | 固定队友角色总数 | 工具执行重叠任务 | 模型请求重叠任务 |
|---|---:|---:|---:|---:|---:|---:|
| DSH | 0/59 | 0 | 0/59 | — | 47/59 | 未汇总 |
| Codex CLI＋SP | 33/59 | 110 | 0/59 | — | 未汇总 | 33/59 |
| LangGraph | 59/59 | 187 | 0/59 | — | 25/59 | 未汇总 |
| Nanobot | 0/59 | 0 | 0/59 | — | 0/59 | 未汇总 |
| Codex | 0/59 | 0 | 0/59 | — | 未知 | 未汇总 |
| OpenCode | 0/59 | 0 | 0/59 | — | 2/59 | 未汇总 |
| LATTE 适配版 · 5轮 | 未知 | 未知 | 59/59 | 156 | 0/59 | 未汇总 |
| LATTE 适配版 · 20轮 | 未知 | 未知 | 59/59 | 145 | 0/59 | 未汇总 |

Codex CLI＋SP在33题创建语义子会话，共110个；33题有同题模型请求的正时长重叠。模型请求重叠不等于工具执行重叠，不能与DSH的47题工具重叠直接合并为同一种并行率。LATTE固定队友角色也不等于动态创建的父子会话。

## 统计口径

- 其他系统固定使用用户指定提交[`4087a0d`](https://github.com/xi474/benchmark/blob/4087a0de781761e6c454bad9c160dc931c682bea/results/upstream59-v21-glm53-low-20261127/README.md)的结果，保留LATTE 20轮配置的正式59题分数。
- 逐题核对了全部59题的题面与评分登记哈希；Reward均为delivery-bonus-50-v1，总满分138，API总数803。API按用例微平均统计，严格通过要求整题全部检查通过。
- 六套原系统的E2E是Harbor finished_at−started_at，包含环境、Agent、归档和Harbor评分；Codex CLI＋SP的E2E是单题工作区准备至Actor、请求排空和独立评分结束。两者均不按跨任务并发数相除，但计时边界尚非完全相同，表中时间差不能单独证明SP的因果加速或减速。
- 费用统一按每百万token：命中输入2元、未命中输入8元、输出28元估算；推理token包含在输出中。各配置未知用量请求均为0，费用不是账单。
- 隐藏verifier仅用于事后评分。各框架工具、预算和控制流程保留各自发布配置，此表比较已发布系统结果。

## 完整数据

- [七套Harness的413格矩阵 JSON](<local-artifacts://windows-user xi/Desktop/主实验/GLM53-U59-Harness总账-20261127/publish/matrix-413.json>) · [逐题质量矩阵](<local-artifacts://windows-user xi/Desktop/主实验/GLM53-U59-Harness总账-20261127/publish/matrix-with-codex-sp.md>)
- [包含LATTE 20轮配置的472格矩阵 JSON](<local-artifacts://windows-user xi/Desktop/主实验/GLM53-U59-Harness总账-20261127/publish/matrix-472.json>)
- [汇总与排序 JSON](<local-artifacts://windows-user xi/Desktop/主实验/GLM53-U59-Harness总账-20261127/publish/summary-with-codex-sp.json>) · [Codex CLI＋SP 59题数据](<local-artifacts://windows-user xi/Desktop/主实验/GLM53-U59-Harness总账-20261127/publish/codex-sp-results59.json>)
- [Codex CLI＋SP完整报告](<local-artifacts://windows-user xi/Desktop/主实验/GLM53-U59-Harness总账-20261127/publish/CODEX-SP.md>) · [原始六套Harness及LATTE报告](<local-artifacts://windows-user xi/Desktop/主实验/GLM53-U59-Harness总账-20261127/publish/README.md>)
