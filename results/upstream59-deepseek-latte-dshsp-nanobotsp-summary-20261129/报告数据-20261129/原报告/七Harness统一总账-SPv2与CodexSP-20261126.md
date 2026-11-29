# Upstream59 七 Harness 统一总账（更新：SP v2 与 Codex＋SP）

更新日期：2026-11-26。本版以 **SemanticParallel v2 替换旧 SP 主表行**，并新增 **Codex CLI＋SP**，因此由原七方扩展为八套系统配置。旧 SP 只保留在版本演进对照中，不重复计作第九个 Harness。

## 一、整体结果：按Reward重新排序

全部系统均为 U59 同一59题、核心 API 分母803、Reward 满分138，评分规则为 `delivery-bonus-50-v1`。执行后端为 DeepSeek V4 Pro 普通模式；系统功能、预算、重放及运行日期并非全部相同。Harness名称置于首列、Reward紧随其后，按Reward降序排列；若相同，再按严格通过题数降序。

| Harness / 配置 | Reward /138 | 排名 | Strict | 核心 API acc | 公开通过 | 已记录 DeepSeek 费用：统一峰价 | 题均时间：秒〔范围/覆盖〕 |
|---|---:|---:|---:|---:|---:|---:|---|
| **Codex＋SP** | **111.405701** | 1 | 43/59（72.88%） | 712/803（88.67%） | 57/59 | $24.4189–$25.2405 | 511.53〔全链路，59/59题〕 |
| **Codex** | **97.306571** | 2 | 38/59（64.41%） | 683/803（85.06%） | 53/59 | $20.0294 | 960.34〔全链路，59/59题〕 |
| **DSH** | **91.162733** | 3 | 36/59（61.02%） | 633/803（78.83%） | 原矩阵未给出 | $9.9274 | 495.82〔全链路，57/59题〕 |
| **SP v2** | **90.421799** | 4 | 31/59（52.54%） | 676/803（84.18%） | 54/59 | $42.6302 | 335.18〔调整后Actor，含69次执行/59题〕 |
| **Nanobot** | **87.535218** | 5 | 32/59（54.24%） | 647/803（80.57%） | 原矩阵未给出 | $11.1822 | 575.26〔全链路，58/59题〕 |
| **LangGraph** | **47.048183** | 6 | 18/59（30.51%） | 382/803（47.57%） | 原矩阵未给出 | $9.6242 | 403.85〔全链路，58/59题〕 |
| **OpenCode** | **39.017869** | 7 | 14/59（23.73%） | 279/803（34.74%） | 原矩阵未给出 | $3.5972 | 203.00〔全链路，59/59题〕 |
| **LATTE** | **23.025515** | 8 | 4/59（6.78%） | 187/803（23.29%） | 原矩阵未给出 | $25.4858 | 420.94〔全链路，57/59题〕 |

**整体结果：Codex＋SP 在本次八方汇总中 Strict、API acc 和 Reward 均为第一；SP v2 的 Strict 排第5、API acc 排第3、Reward 排第4。** 这是归档成绩排序，不是所有变量严格匹配的因果消融结论。

八方共472个任务试次条目，Strict 合计 **216/472**，API 合计 **4199/6424**，Reward 合计 **586.923589/1104**。这些是系统×任务条目之和，不能当作一个模型的独立准确率；可解题并集见第六节。

### 主表的必要口径

- **价格统一，费用范围仍须区分。** 全表使用冻结峰价：缓存命中输入 `$0.044/Mtoken`、未命中输入 `$1.32/Mtoken`、输出 `$3.96/Mtoken`。SP v2 按完整69次执行的真实 DeepSeek usage 重新计价，不直接把旧报告四舍五入金额乘2。C4历史单价及本地预测器GPU成本未完整记录，故此列是 DeepSeek 模型费用，不能称为全系统总成本。其余官方矩阵费用来自逐格四位小数汇总，Codex更新为发布包中的逐笔重算值。
- **MP24保留未知用量。** Codex＋SP共3,605次请求，3,604次已结算，1次SSE超时未返回usage；其费用列为已结算下界至保留预算上界，不把未知请求填零。
- **时间不能混作严格同边界速度榜。** SP v2 使用用户指定的扣除已确认异常等待后的Actor时间，包含全部复测摊回59题，不含事后评分；其余全链路时间包含环境/Agent/评分。DSH、LangGraph、LATTE、Nanobot还分别仅有57、58、57、58题完整时间。保留展示，不据此宣称SP v2速度全场第一。
- **Codex时间已更新。** 旧矩阵排除2个不完整记录后为983.97秒/题；Codex＋SP发布包补齐59题并重算为960.34秒/题。本版采用后者，不再沿用旧984秒。
- **成绩采用次数不同。** SP v2为69次执行后采用59份结果；历史归档以隐藏检查通过数、再按Reward选择重放结果。隐藏评分没有作为Actor修复反馈，但参与事后选择，不能等同单次成功率。Codex＋SP为每题一次的59次执行。

## 二、各指标重新排名

质量指标越高越好；费用指标越低越好。费用排序仅限上述 DeepSeek 模型通道，含复测及所有已记录握手、影子、子分支请求。Codex＋SP未知用量区间不会改变本表费用名次。

| 系统 | Reward排名 | Strict排名 | API acc排名 | 模型费用排名 | 模型费用/Strict排名 |
|---|---:|---:|---:|---:|---:|
| Codex＋SP | 1/8 | 1/8 | 1/8 | 6/8 | 6/8 |
| Codex | 2/8 | 2/8 | 2/8 | 5/8 | 4/8 |
| DSH | 3/8 | 3/8 | 5/8 | 3/8 | 2/8 |
| SP v2 | 4/8 | 5/8 | 3/8 | 8/8 | 7/8 |
| Nanobot | 5/8 | 4/8 | 4/8 | 4/8 | 3/8 |
| LangGraph | 6/8 | 6/8 | 6/8 | 2/8 | 5/8 |
| OpenCode | 7/8 | 7/8 | 7/8 | 1/8 | 1/8 |
| LATTE | 8/8 | 8/8 | 8/8 | 7/8 | 8/8 |

| 系统 | 统一峰价模型费用 / 严格通过一题 |
|---|---:|
| OpenCode | $0.2569 |
| DSH | $0.2758 |
| Nanobot | $0.3494 |
| Codex | $0.5271 |
| LangGraph | $0.5347 |
| Codex＋SP | $0.5679–$0.5870 |
| SP v2 | $1.3752 |
| LATTE | $6.3714 |

不沿用旧文“时间轴三项全部第一”“已处于全局Pareto前沿”的表述：时间覆盖/边界、SP结果采用方式和费用完整度仍有差异。本版可以确认质量排序及已记录模型费用；稳定的准确率—成本—延迟优势需要匹配预算与负载的重复实验。

## 三、SP v2 相对旧 SP 的变化

以下两代均按所有实际执行计费、按同一故障区间算法调整Actor耗时。旧版共68次执行，v2共69次；全部59题的业务失败、正常慢任务和真实token均保留。

| 指标 | 旧 SP | SP v2 | 变化 |
|---|---:|---:|---|
| 公开通过 | 56/59 | 54/59 | −2题 |
| Strict，历史重放后采用 | 28/59 | 31/59 | **＋3题，＋5.08个百分点** |
| Strict，仅首轮59次 | 25/59 | 28/59 | ＋3题 |
| API acc | 669/803，83.31% | 676/803，84.18% | **＋7例，＋0.87个百分点** |
| Reward /138 | 85.361619 | 90.421799 | ＋5.060180，＋5.93% |
| 调整后Actor题均秒，含复测 | 335.97 | 335.18 | −0.23%，基本持平 |
| 同峰价 DeepSeek 费用，含复测 | $44.116445 | $42.630249 | 约−3.37% |
| DeepSeek输入token | 209,897,807 | 214,677,337 | ＋2.28% |
| DeepSeek输出token | 2,037,234 | 1,726,617 | −15.25% |
| 输入加权prompt-cache命中率 | 89.99% | 90.38% | ＋0.39个百分点 |

严格新增8题：C055、C074、MP02、MP15、MP20、MS02、MS30、N17；回退5题：C007、MP03、MP08、MP09、MP10。API改善45例、回退38例，净增7例。因此是总体小幅质量改善，同时存在回退，不能称为全任务稳定提升。

旧附件 `$37.84` 来自主轮4,508笔请求的重算，未完整纳入重放；本版已换成全部执行的DeepSeek费用。旧金额还混有辅助模型估价，与本版DeepSeek单通道口径不同，不能把它和v2的 `$42.63` 直接相减后解释成成本上涨。

## 四、Codex＋SP 相对历史 Codex 的变化

| 指标 | 历史 Codex | Codex＋SP | 变化 |
|---|---:|---:|---|
| 公开通过 | 53/59 | 57/59 | ＋4题 |
| Strict | 38/59 | 43/59 | **＋5题，＋8.47个百分点** |
| API acc | 683/803，85.06% | 712/803，88.67% | **＋29例，＋3.61个百分点** |
| Reward /138 | 97.306571 | 111.405701 | ＋14.099130，＋14.49% |
| 全链路E2E总和，秒 | 56,660.05 | 30,180.19 | −46.73% |
| 全链路题均E2E，秒 | 960.34 | 511.53 | −46.73% |
| Actor题均秒 | 928.09 | 500.36 | −46.09% |
| 已结算输入token | 102,671,587 | 111,824,241 | ＋8.91% |
| 已结算输出token | 3,327,098 | 1,965,694 | −40.92% |
| 已结算输入加权prompt-cache命中率 | 98.22% | 91.79% | −6.43个百分点 |
| 统一峰价模型费用 | $20.0294 | $24.4189–$25.2405 | ＋21.92%至＋26.02% |

Codex＋SP有44/59题由Runtime创建语义分支，共191个子线程；42题具有完整的Offer→独立模型规划→子工具执行→Join→父恢复链路。模型原生 `spawn_agent` 调用为0，分支由Runtime经Codex FullHistory fork创建。分支创建、协议完整和实际重叠是不同指标；这轮有实际请求重叠证据，但重叠秒数不能直接当作反事实节省。

**当前属于部分功能移植。** 使用 `forced-positive` 预测器、`forced_parallel` Offer策略；真实Qwen32B价值预测、完整C4摘要闭环、分支difficulty/length与原版 `serial_p02/run_tests/finish_task` 尚未完整接通。它与SP v2共享核心编排思路，不是完全同配置的Rust复刻。

历史Codex与本轮在日期、环境、预算和系统路径上存在差异。无子分支的15题Actor时间同样下降44.25%，且全局输出减少40.92%；因此46.73%是历史系统结果差异，不能全部归因于语义并行。MP24一次SSE超时的未知usage已保留区间；MP13长输出未完成补丁、C055空交付等失败没有剔除。

## 五、家族分解

单元格为“Strict通过数；API通过数/家族API总数”。

| 系统 | C（20题） | MS（10题） | MP（25题） | N（4题） |
|---|---|---|---|---|
| Codex＋SP | 13；148/181 | 7；90/101 | 20；438/482 | 3；36/39 |
| Codex | 11；135/181 | 4；54/101 | 20；461/482 | 3；33/39 |
| DSH | 10；116/181 | 5；58/101 | 17；420/482 | 4；39/39 |
| SP v2 | 9；117/181 | 5；87/101 | 14；436/482 | 3；36/39 |
| Nanobot | 12；124/181 | 5；49/101 | 12；438/482 | 3；36/39 |
| LangGraph | 7；75/181 | 0；8/101 | 8；263/482 | 3；36/39 |
| OpenCode | 4；51/181 | 2；19/101 | 5；176/482 | 3；33/39 |
| LATTE | 2；51/181 | 1；25/101 | 1；81/482 | 0；30/39 |

## 六、可解题并集与独有贡献

官方六方至少一套Strict通过：**49/59**；加SP v2后：**53/59**；再加Codex＋SP后：**56/59**。

- SP v2通过的原六方全败题：**C056、MS12、MS23、MS30**。
- Codex＋SP通过的原六方全败题：**C011、C056、MP06、MS12、MS23、MS42**。
- 在八方结果中，SP v2独有严格通过：**MS30**；Codex＋SP独有严格通过：**C011、MP06、MS42**。
- 八方仍全部严格失败：**C049、C058、C062**。

这是现有单轮/历史采用集合的互补性，不等于稳定独家能力。旧附件“三题SP独家救回”已随新增Codex＋SP失效，不能继续原样引用。

## 七、SP系统已经做了哪些改进

### 7.1 保留的核心机制

SP v2采用归档冻结配置：Qwen32B/value_v2、Fork、原生H3A（131072字符/12批有效增量）、C4每4次成功提交刷新、普通串行自检预算300秒，保留G1、Knowledge和E1。不能把后来共享默认的600秒预算或V55功能倒算进本轮。

| 机制 | 实现方法 | 目的与边界 |
|---|---|---|
| 语义前沿与Runtime安全校验 | LLM描述候选工作、读写范围和证据；Runtime维护账本、校验证据与冲突，再决定可用宽度 | 不提前提供理想DAG；候选数量不直接等于安全并行度 |
| value_v2并行价值 | 预测器返回是否值得并行及理由，综合难度、长度、负载差异与协调成本 | SP v2用Qwen32B；Codex移植当前强制正判断，不能认为已复现价值模型 |
| Offer→规划→Fork/Join | 先发Offer，由模型提交分支计划，再由Runtime创建继承上下文的子分支，Join后回注结果 | 明确计划/执行/验收边界，分支完成不自动证明根业务正确 |
| H3A握手输入 | 权威快照＋精确增量＋独立历史摘要＋控制尾部；原版131072字符预算、12批有效增量重建 | 目标是稳定前缀；API缓存命中不等于物理GPU KV共享 |
| C4与影子执行 | 原版C4每4次成功提交刷新历史摘要；握手期间可预生成影子业务请求，经过前沿/阶段/权限校验后采用 | 不能将全部握手时长算作可折叠收益；Codex完整C4未接通 |
| P0-2、Knowledge与E1 | 隔离API测试入口，通用知识启发边界/结构反例；失败回执反馈给模型并提供有界恢复 | 自生成预期仍可能与实现共享误解，测试通过不等于完整规则通过 |

### 7.2 SP v2相对旧版的实际新增/调整

| 改动 | 最小方法 | 已有执行证据与限制 |
|---|---|---|
| 已有文件覆盖保护 | 拒绝对非本会话创建且非明确占位的已有文件整文件覆盖，反馈使用apply_patch | 工具和Schema生效；不等于所有拒绝都带来有效修复 |
| Shell写入审计 | 执行前快照已有源码，审计修改/删除并保留回执 | 1773份审计回执，未观测实际回滚，不能称已救回题目 |
| 公开失败同例复验提示 | 获取同一输入的实际输出，列字段差异，集中修复再复验 | 提示已进入；不是独立oracle或已强制接入的根复验器 |
| 子分支反例提示v2 | 从公开业务规则抽取断言，强调完整结构、字段、字面值和同例复测 | 提示已注入；文件完整性交付不能替代功能验收证据 |
| E1失败反馈改进 | 使用完整失败索引与真实回执引用，区分新诊断、源码变化、覆盖改善和无效重复 | 77次失败观测、211次诊断机会、39次恢复请求；事件数不等于修复成功数 |
| 参数超限定向恢复 | 报告实际长度与上限，提供有序分块、offset/truncate等可执行建议 | 减少重复提交同一超长参数，单项收益未独立消融 |
| 并行价值提示完善 | 对均衡重、长短失衡、全轻量分支比较有效重叠和协调成本 | 不设置低/短硬拒绝；总体分数不能证明预测器单项贡献 |

**未计作已验证收益：** v2根集成Runtime复验钩子没有进入真实检查路径；`run_tests`在该冻结版本暴露/调用均为0；L2失分模式门控未启用。后续V55及根业务反例试验不是本表SP v2成绩，不能倒填为本轮已启用机制。

## 八、把SP嫁接进Codex，改了多少内核代码

统计对象为基于 Codex `rust-v0.164.0`、上游提交 `01938b9` 的冻结补丁包；不是对当前脏工作区直接做diff。运行二进制SHA256为 `1426ffa34a13578696f0fde42bff409fd7e989ebf4bf369633709612091b967f`，与U59归档一致。

| 范围 | 文件数 | 新增行 | 删除行 | 说明 |
|---|---:|---:|---:|---|
| Codex既有接入文件 | **17** | **112** | **25** | 改动137行，净增87行；含3个既有测试文件 |
| 新增SP Rust模块 | **7** | **5114** | 0 | 前沿状态、证据/差分视图、价值接口、决策、Fork/Join、报告工具及内嵌测试 |
| 另行恢复的构建模块 | 2 | 259 | 0 | 不是SP算法：file_update.rs 255行、replies.rs 4行 |
| **整个冻结补丁** | **26** | **5485** | **25** | 新增文件9个；总增删5510行，净增5460行 |

既有文件进一步分为：`codex-core`13个文件＋94/−14，`codex-api`3个文件＋16/−9，`guardian`1个文件＋2/−2。主要接入位置是turn/工具路由/工具Schema/会话状态/请求元数据；SP主体集中在新增模块。

| 新增SP文件（相对codex-rs） | 物理行数 | 作用 |
|---|---:|---|
| core/src/semantic_parallel/mod.rs | 2052 | 编排状态、证据采集和协议主逻辑 |
| core/src/semantic_parallel/wire.rs | 1470 | 握手视图、快照/差分与投影 |
| core/src/semantic_parallel/decision.rs | 528 | Offer响应、计划校验及有界恢复 |
| core/src/semantic_parallel/fork.rs | 297 | 原生子线程创建、Join与清理 |
| core/src/semantic_parallel/predictor.rs | 77 | 价值判定接口；当前有强制正模式 |
| core/src/context/world_state/frontier.rs | 121 | 前沿状态类型 |
| core/src/tools/handlers/report_frontier_state.rs | 569 | 报告工具处理与验证 |

**建议引用：修改17个既有Codex文件（新增112行、删除25行），并新增约5.1K行SP控制模块。** 不能只说“改了137行内核”而省略新增实现，也不能把全部5485行都称为既有内核侵入修改。全部为含空行、注释和测试的物理行数，不是净业务SLOC。外部Chat→Responses网关、构建脚本和实验驱动不计入Rust内核统计，因此该数字也不是整个工程移植的全部工作量。

复算：既有文件用 `git apply --numstat -- patch-modified.diff`；新增Rust文件按 `patch-new/` 逐文件统计物理行。逐文件统计与SHA256保存在本次机器可读总账中。

## 九、数据来源与复核记录

1. 原附件已原样备份：[original_attachment.md](<local-artifacts://windows-user xi/Desktop/RAG and KV-cache/自感知并行/CurrentV7-Retest18-20261027/results/20261126-eight-harness-ledger-v2/original_attachment.md>)。本次同时更新原附件与本地报告副本。
2. 六方原矩阵：[matrix_parsed.json](<local-artifacts://windows-user xi/Desktop/主实验/commit_analysis/matrix_parsed.json>)；时间覆盖和费率说明：[deepseek_matrix_fulltext.txt](<local-artifacts://windows-user xi/Desktop/主实验/commit_analysis/deepseek_matrix_fulltext.txt>)。
3. SP v2：[完整59题报告](<local-artifacts://windows-user xi/Desktop/RAG and KV-cache/自感知并行/CurrentV7-Retest18-20261027/reports/SemanticParallel-v2-59题实验报告-20261125.md>)、[final_metrics.json](<local-artifacts://windows-user xi/Desktop/RAG and KV-cache/自感知并行/CurrentV7-Retest18-20261027/results/20261125-v51-full59-recomputed/final_metrics.json>)、[comparison_metrics.json](<local-artifacts://windows-user xi/Desktop/RAG and KV-cache/自感知并行/CurrentV7-Retest18-20261027/results/20261125-semanticparallel-v2-report/comparison_metrics.json>)。
4. Codex＋SP：[U59报告](<local-artifacts://windows-user xi/Desktop/主实验/CodexAndDSH-publish/experiments/u59-codex-sp-20261126/report.md>)、[results59.json](<local-artifacts://windows-user xi/Desktop/主实验/CodexAndDSH-publish/experiments/u59-codex-sp-20261126/results59.json>)、[归档验证](<local-artifacts://windows-user xi/Desktop/主实验/CodexAndDSH-publish/experiments/u59-codex-sp-20261126/validation.json>)。归档验证覆盖59题分数、250份父子会话、7973个manifest条目、599个校验和及3604次已结算请求。
5. 移植补丁：[patch-modified.diff](<local-artifacts://windows-user xi/Desktop/主实验/SemanticParallel/codex-cli-graft/patch-modified.diff>)及同目录 `patch-new/`；[机制与限制交接](<local-artifacts://windows-user xi/Desktop/RAG and KV-cache/output/CodexCLI-SP移植与Nanobot-DSH交接_20261126.md>)。
6. 本版八方逐题质量矩阵：[eight_harness_task_matrix.md](<local-artifacts://windows-user xi/Desktop/RAG and KV-cache/自感知并行/CurrentV7-Retest18-20261027/results/20261126-eight-harness-ledger-v2/eight_harness_task_matrix.md>)；[机器可读总账](<local-artifacts://windows-user xi/Desktop/RAG and KV-cache/自感知并行/CurrentV7-Retest18-20261027/results/20261126-eight-harness-ledger-v2/ledger.json>)；[复算脚本](<local-artifacts://windows-user xi/Desktop/RAG and KV-cache/自感知并行/CurrentV7-Retest18-20261027/results/20261126-eight-harness-ledger-v2/build_ledger.py>)；[一致性检查](<local-artifacts://windows-user xi/Desktop/RAG and KV-cache/自感知并行/CurrentV7-Retest18-20261027/results/20261126-eight-harness-ledger-v2/validation.json>)。

本次仅重新整理已有成绩、核算峰价费用、复核源码改动与归档，不启动新的在线模型实验。原始trace、评分文件及候选代码未修改。
