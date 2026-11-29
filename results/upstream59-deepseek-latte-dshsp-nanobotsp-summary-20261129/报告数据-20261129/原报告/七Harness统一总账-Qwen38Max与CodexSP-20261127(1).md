# Upstream59 七 Harness 统一总账（Qwen3.8-Max 后端版）

更新日期：2026-11-27。本版将后端统一为 **Qwen3.8-Max（全部请求 `enable_thinking=false`）**，收录官方六方（Codex、DSH、OpenCode、LangGraph、LATTE 适配版、Nanobot）与 **Codex CLI＋SP**，共七套系统配置。按用户要求，**原生 SP 系统（SP v2，DeepSeek 后端）结果暂不加入**，其成绩保留在 2026-11-26 版八方总账中。

## 一、整体结果：按Reward重新排序

全部系统均为 U59 同一 59 题（v2.1.0 冻结题库）、核心 API 分母 803、Reward 满分 138，评分规则为 `delivery-bonus-50-v1`。执行后端均为 Qwen3.8-Max 普通模式（关闭推理）；系统功能、预算、重放及运行日期并非全部相同。Harness 名称置于首列、Reward 紧随其后，按 Reward 降序排列；若相同，再按严格通过题数降序。

| Harness / 配置 | Reward /138 | 排名 | Strict | 核心 API acc | 公开通过 | 统一峰价等价费用：USD〔非账单〕 | 题均时间：秒〔范围/覆盖〕 |
|---|---:|---:|---:|---:|---:|---:|---|
| **Codex＋SP** | **94.104675** | 1 | 30/59（50.85%） | 708/803（88.17%） | 59/59 | $13.8344 | 221.65〔全链路，59/59题〕 |
| **LangGraph** | **89.406568** | 2 | 28/59（47.46%） | 691/803（86.05%） | 57/59 | $11.5586 | 440.43〔全链路，59/59题〕 |
| **Codex** | **87.609746** | 3 | 28/59（47.46%） | 651/803（81.07%） | 57/59 | $5.2180 | 217.70〔全链路，59/59题〕 |
| **Nanobot** | **87.225714** | 4 | 28/59（47.46%） | 664/803（82.69%） | 55/59 | $8.7459 | 339.54〔全链路，59/59题〕 |
| **DSH** | **85.891241** | 5 | 27/59（45.76%） | 656/803（81.69%） | 56/59 | $6.2250 | 245.24〔全链路，59/59题〕 |
| **OpenCode** | **78.900686** | 6 | 23/59（38.98%） | 636/803（79.20%） | 57/59 | $5.6577 | 224.43〔全链路，59/59题〕 |
| **LATTE 适配版** | **0.846154** | 7 | 0/59（0%） | 7/803（0.87%） | 1/59 | $1.6989 | 61.85〔56格空规划早退，59/59格〕 |

**整体结果：Codex＋SP 在本次七方汇总中 Strict、API acc 和 Reward 均为第一；但其等价费用最高（7/7）、每严格通过一题的等价费用最贵（6/7）。** 六方中 LangGraph 的 API acc 与 Reward 最高，Codex 的题均时间最短。LATTE 的短时间和低消耗来自 56 格五轮空规划早退，不是高效率。这是归档成绩排序，不是所有变量严格匹配的因果消融结论。

七方共 413 个任务试次条目（六方 354＋Codex＋SP 59），Strict 合计 **164/413**，API 合计 **4013/5621**，Reward 合计 **523.984784/966**。这些是系统×任务条目之和，不能当作一个模型的独立准确率；可解题并集见第五节。

### 主表的必要口径

- **费用是统一峰价等价，不是账单。** 全表使用冻结峰价：缓存命中输入 `$0.044/Mtoken`、未命中输入 `$1.32/Mtoken`、输出 `$3.96/Mtoken`。六方按逐格 token 与命中率重算（本机脚本复核）；Codex＋SP 采用其报告值 $13.83440256。实际 Qwen 账单、Token Plan 扣费与剩余额度均未取得，此列只用于分离 token 消耗，不能称为现金支出。六方原报告另有其自定目录价口径（输入 ¥12/M、输出 ¥36/M，无缓存折扣）：选定 354 格合计 ¥2644.42，含全部历史 attempt 为 ¥2746.41，均非实际扣费。
- **时间不能混作严格同边界速度榜。** 六方完整 E2E 取 Harbor `finished_at − started_at`（含环境启动、Agent、阶段切换与正式评分），59/59 格完整；Codex＋SP 为单题准备＋Actor＋排空＋评分，59/59 题，其中 C007 因清单修复采用阶段求和，其余 58 题用外层单题计时。两批基础设施与并发不同，不据此宣称某一方速度全场第一。LATTE 均值 61.85 秒是早退结果，不能解释为高效率。
- **Codex＋SP 与六方 Codex 是不同日期、不同基础设施的两次运行。** 六方主批为 2026-11-26（首试次 11:58:57、末补跑 17:08:21，约 5 小时 9 分，最多 6 Harbor 并发，统一 2M 累计 token 门禁、输出上限 32768、OpenCode 原生 8192）；Codex＋SP 为 2026-11-27 归档（Actor 3600 秒、宽度 4、线程上限 5、join 1200 秒）。两者模型与 `enable_thinking=false` 一致、题库与 reward 政策一致，但预算与系统路径不同。
- **成绩采用次数不同。** 六方最终每格只选一个结果：原主批 317 格＋OpenCode Git 修复 7 格＋LATTE 接口修复 27 格＋LATTE 服务恢复 3 格＝354 格，选择按已授权基础设施恢复版本，不取最高分。Codex＋SP 为每题一次的 59 次执行。六方另有 33 条旧付费 attempt（全部历史请求 15630 发出/15629 结算/1 未知）保留在审计中，未知的是 LATTE MS02 一次真实 HTTP 429。
- **公开通过与 Strict 由各自流水线的独立评分产生**，但作用于同一冻结题库 v2.1.0、同一 803 核心检查分母与同一 reward 政策；六方评分前后哈希与冻结登记核对一致，Codex＋SP 保留完整评分回执。

## 二、各指标重新排名

质量指标越高越好；费用指标越低越好。费用排序仅限上表统一峰价等价口径（非账单），含各自全部已结算请求。LATTE 0 题严格通过，费用/Strict 不定义，其余按实际值排名。

| 系统 | Reward排名 | Strict排名 | API acc排名 | 等价费用排名 | 等价费用/Strict排名 |
|---:|---:|---:|---:|---:|---:|
| Codex＋SP | 1/7 | 1/7 | 1/7 | 7/7 | 6/7 |
| LangGraph | 2/7 | 2/7 | 2/7 | 6/7 | 5/7 |
| Codex | 3/7 | 3/7 | 5/7 | 2/7 | 1/7 |
| Nanobot | 4/7 | 4/7 | 3/7 | 5/7 | 4/7 |
| DSH | 5/7 | 5/7 | 4/7 | 4/7 | 2/7 |
| OpenCode | 6/7 | 6/7 | 6/7 | 3/7 | 3/7 |
| LATTE 适配版 | 7/7 | 7/7 | 7/7 | 1/7 | —（0题严格通过） |

Strict 排名中 LangGraph、Codex、Nanobot 同为 28/59，按 Reward 高低依次排 2/3/4；本轮每格一次有效运行，不能把通过数量并列当作能力相等或已证明统计等效（三套通过的具体题目并不相同，见第四节）。

| 系统 | 统一峰价等价费用 / 严格通过一题 |
|---|---:|
| Codex | $0.1864 |
| DSH | $0.2306 |
| OpenCode | $0.2460 |
| Nanobot | $0.3124 |
| LangGraph | $0.4128 |
| Codex＋SP | $0.4611 |
| LATTE 适配版 | — |

不沿用“时间轴三项全部第一”“已处于全局Pareto前沿”的表述：Codex＋SP 的质量第一以最高的等价费用和最高的单题严格通过成本换得；Codex 在六方中 E2E 最短但 API acc 仅第 5。本版可以确认质量排序及按统一峰价折算的等价消耗；稳定的准确率—成本—延迟优势需要匹配预算与负载的重复实验。

## 三、Codex＋SP 相对 Codex 的变化（同 Qwen 后端）

以下两行均为 Qwen3.8-Max、`enable_thinking=false`、同一 U59 v2.1.0 题库与 reward 政策。Codex 行为六方主批（2026-11-26），Codex＋SP 行为 2026-11-27 归档；前者 `forced_delegation=false`、0 个原生子身份，后者使用 `forced-positive` 预测器与 `forced_parallel` Offer 策略。

| 指标 | Codex（Qwen） | Codex＋SP（Qwen） | 变化 |
|---|---:|---:|---|
| 公开通过 | 57/59 | 59/59 | ＋2题 |
| Strict | 28/59 | 30/59 | **＋2题，＋3.39个百分点** |
| 完整性失败 | 2（C011、MS30） | 0 | −2题 |
| API acc | 651/803，81.07% | 708/803，88.17% | **＋57例，＋7.10个百分点** |
| Reward /138 | 87.609746 | 94.104675 | ＋6.494929，＋7.41% |
| 完整E2E总和，秒 | 12,844.56 | 13,077.61 | ＋1.81% |
| 完整E2E题均，秒 | 217.70 | 221.65 | ＋1.81% |
| Agent/Actor题均秒 | 178.23 | 193.56 | ＋8.60% |
| 已结算输入token | 30,933,446 | 61,522,809 | ＋98.90% |
| 已结算输出token | 442,683 | 699,597 | ＋58.03% |
| 已结算输入加权prompt-cache命中率 | 94.67% | 89.35% | −5.32个百分点 |
| 请求次数 | 1,660 | 2,780 | ＋67.47% |
| 统一峰价等价费用 | $5.2180 | $13.8344 | ＋165.13% |

严格新增 7 题：C011、MP12、MP16、MP23、MS11、N11、N24；回退 5 题：MP15、MP25、MS02、MS41、N22；净增 2 题。API 改善 18 题共 ＋74 例，回退 7 题共 −17 例，净增 57 例。Codex＋SP 把六方 Codex 的两个完整性失败题（C011、MS30）都转为公开通过，其中 C011 严格通过。

Codex＋SP 有 45/59 题由 Runtime 创建语义子分支，共 229 个子线程；六方 Codex 原生子身份为 0/59。真实同题 HTTP 请求重叠任务 45/59，重叠墙钟累计 1,259.10 秒。分支由 Runtime 经 Codex FullHistory fork 创建；分支创建、协议完整和实际重叠是不同指标，重叠秒数不能直接当作反事实节省。与 DeepSeek 端 SP 使输出 token 下降 40.92% 不同，Qwen 端 SP 的输入与输出 token 均显著上升（＋98.90%/＋58.03%），同时 E2E 基本持平（＋1.81%）——这不能脱离“两次运行日期、基础设施、预算不同”直接解释为模型×并行交互。

**当前属于部分功能移植。** 使用 `forced-positive` 预测器、`forced_parallel` Offer 策略；真实价值预测（DeepSeek 端为 Qwen32B value_v2）、完整 C4 摘要闭环、分支 difficulty/length 与原版 `serial_p02/run_tests/finish_task` 尚未完整接通。它与此前 SP v2 共享核心编排思路，不是完全同配置的 Rust 复刻。六方 Codex 与本轮在日期、环境、预算和系统路径上存在差异，＋2 题 Strict 不能全部归因于语义并行。

## 四、家族分解

单元格为“Strict通过数；API通过数/家族API总数”。任务构成为 C 20 题、MS 10 题、MP 25 题、N 4 题；API 分母依次为 181、101、482、39。

| 系统 | C（20题） | MS（10题） | MP（25题） | N（4题） |
|---|---|---|---|---|
| Codex＋SP | 10；148/181 | 4；91/101 | 13；433/482 | 3；36/39 |
| LangGraph | 10；141/181 | 6；78/101 | 12；446/482 | 0；26/39 |
| Codex | 9；138/181 | 5；77/101 | 12；406/482 | 2；30/39 |
| Nanobot | 9；137/181 | 5；87/101 | 12；408/482 | 2；32/39 |
| DSH | 9；131/181 | 5；75/101 | 13；424/482 | 0；26/39 |
| OpenCode | 6；123/181 | 4；71/101 | 10；409/482 | 3；33/39 |
| LATTE 适配版 | 0；7/181 | 0；0/101 | 0；0/482 | 0；0/39 |

LangGraph 是唯一 C 组严格通过数与 Codex＋SP 持平的系统；MS 组最高严格通过（6）属于 LangGraph，但其 N 组 0 题通过。LATTE 的 7 例 API 全部来自 C031 一题。

## 五、可解题并集与独有贡献

官方六方至少一套 Strict 通过：**44/59**；加 Codex＋SP 后：**45/59**。

- Codex＋SP 通过而六方全败题：**N11**。
- 在七方结果中独有严格通过：Codex＋SP **N11**；Codex **MP15**；DSH **C068**；LangGraph **C033、C055、C069、MP03、MP06**；Nanobot **C062、C074**；OpenCode 与 LATTE 无。
- 七方仍全部严格失败：**C009、C031、C049、C058、MP01、MP08、MP09、MP10、MP24、MP26、MS14、MS28、MS30、MS42**（14 题）。

对照 DeepSeek 端八方总账仅 C049、C058、C062 三题全败；Qwen 端全败面明显扩大，C062 在 Qwen 端由 Nanobot 救回。这是现有单轮/最终选定集合的互补性，不等于稳定独家能力。

## 六、Codex＋SP 在 Qwen 后端下的机制状态

本轮沿用与 DeepSeek 端同一冻结 Codex Linux 二进制（SHA256 `1426ffa34a13578696f0fde42bff409fd7e989ebf4bf369633709612091b967f`）与同一补丁包：`forced-positive`、`forced_parallel`、FullHistory fork、宽度 4、线程上限 5、join 1200 秒、Actor 3600 秒及原 token/输出/等价预算门控；Qwen Token Plan 兼容端点经 Chat→Responses 适配，请求快照记录模型与 `enable_thinking=false`。C4 完整闭环、真实预测器、原版 Python `serial_p02` 未接通，本轮不补入这些功能。六方本轮 `forced_delegation=false` 且 Codex 原生子身份 0/59，因此 Codex＋SP 的 45/59 分支来自 SP 嫁接路径，不是 Codex 原生委派。

## 七、把SP嫁接进Codex，改了多少内核代码

与 DeepSeek 端为同一冻结补丁（基于 Codex `rust-v0.164.0`、上游提交 `01938b9`），不随本次 Qwen 运行而改变：

| 范围 | 文件数 | 新增行 | 删除行 | 说明 |
|---|---:|---:|---:|---|
| Codex既有接入文件 | **17** | **112** | **25** | 改动137行，净增87行；含3个既有测试文件 |
| 新增SP Rust模块 | **7** | **5114** | 0 | 前沿状态、证据/差分视图、价值接口、决策、Fork/Join、报告工具及内嵌测试 |
| 另行恢复的构建模块 | 2 | 259 | 0 | file_update.rs 255行、replies.rs 4行，不是SP算法 |
| **整个冻结补丁** | **26** | **5485** | **25** | 新增文件9个；总增删5510行，净增5460行 |

**建议引用：修改17个既有Codex文件（新增112行、删除25行），并新增约5.1K行SP控制模块。** 全部为含空行、注释和测试的物理行数；外部网关、构建脚本和实验驱动不计入 Rust 内核统计。

## 八、数据来源与复核记录

1. 六方 Qwen 报告：[benchmark 仓库 release 分支提交 `6e394605c2359b1e64a36e8def58bd4db06ab884`](https://github.com/xi474/benchmark/commit/6e394605c2359b1e64a36e8def58bd4db06ab884)（“results: publish Qwen59 six-harness report and all trace attempts”）下的 [报告.md](<local-artifacts://windows-user xi/Desktop/主实验/benchmark_repo/results/upstream59-v21-qwen38-max-off-20261126/report/报告.md>)、[selected-cells.csv](<local-artifacts://windows-user xi/Desktop/主实验/benchmark_repo/results/upstream59-v21-qwen38-max-off-20261126/report/selected-cells.csv>)、[harness-summary.csv](<local-artifacts://windows-user xi/Desktop/主实验/benchmark_repo/results/upstream59-v21-qwen38-max-off-20261126/report/harness-summary.csv>)、audit.json。冻结题库 v2.1.0 为同分支提交 `669bc935d89b58350962efaf523be5884e7e8677`，已核验为 6e39460 的祖先，两实验题库一致。
2. Codex＋SP Qwen：[report.md](<local-artifacts://windows-user xi/Desktop/主实验/CodexAndDSH-publish/experiments/u59-codex-sp-qwen38max-20261127/report.md>)、[results59.json](<local-artifacts://windows-user xi/Desktop/主实验/CodexAndDSH-publish/experiments/u59-codex-sp-qwen38max-20261127/results59.json>)、[tasks59.csv](<local-artifacts://windows-user xi/Desktop/主实验/CodexAndDSH-publish/experiments/u59-codex-sp-qwen38max-20261127/tasks59.csv>)、[complete-metrics59.json](<local-artifacts://windows-user xi/Desktop/主实验/CodexAndDSH-publish/experiments/u59-codex-sp-qwen38max-20261127/complete-metrics59.json>)、validation.json（本地发布副本；该仓库在 GitHub 上当前不可公开访问，以本地副本为准）。
3. 本版七方汇总与复算：[qwen59_ledger_compute.py](<local-artifacts://windows-user xi/Desktop/主实验/qwen59_ledger_compute.py>)。六方等价费用由逐格 token×命中率按统一峰价重算；家族分解、排名、并集与逐题 Strict 差异均由脚本复核。两来源任务集逐题比对一致（59/59 相同），核心 API 分母均为 803。
4. 未加入：原生 SP v2（DeepSeek 后端）成绩，按用户要求暂不加入；DeepSeek 端 Codex＋SP（Reward 111.405701）与八方总账见 2026-11-26 版《七Harness统一总账-SPv2与CodexSP》。

本次仅重新整理已有成绩、核算统一峰价等价费用与复核口径，不启动新的在线模型实验。原始 trace、评分文件及候选代码未修改。
