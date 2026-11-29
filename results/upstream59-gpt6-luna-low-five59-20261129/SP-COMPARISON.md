# 已触发样例：原生引擎委派与SP移植的区别

本节只做已有trace和注册的离线机制比较，没有发起新试次。本轮Luna组与既有DeepSeek SP组模型不同，不能用两侧accuracy、E2E或费用直接计算SP的因果收益。Codex本轮还带[自定义可选委派提醒](CONDITIONS.md)，不应称纯默认提示组。

## 具体看C011：拆出的业务工作可以相同

本轮Nanobot C011确实创建两个子Agent：一个实现`material_demand`的BOM展开，一个实现`line_windows`的产线时间窗；两个调用都限制只写各自文件并要求组件检查。

进一步核对发现，两次spawn来自**不同模型响应**，都设`wait=true`；父Agent在第二次决策输入中已经拿到第一个子的完成结果，内容明确说明物料需求已实现、组件检查已通过。因此这个例子是**先委派并等待第一项，再委派第二项**，不是两个子任务的并行执行证明。

既有DSH-SP的同题C011也是`line_windows`与`material_demand`两项。其审计记录父端`sp_report_frontier`3次、`sp_decide_offer`1次、`sp_plan_contract`1次、`sp_merge`1次、`sp_verify_root`2次、`sp_check_boundary`1次和`sp_finish`1次；创建2个SP来源子会话，分别有7和5次独立模型消息，父接收记录均为真，子回合峰值重叠为2。完整原审计见[参考证据](evidence/sp-c011-reference.json)。

这里SP展示出的差别是把可独立的工作落实到有重叠的受控分支及合流，而不是“只有SP才能想到分成这两个组件”。本题公开工作区已经提供独立业务文件和工作单元，不能据此声称SP发现了原生系统无法识别的更细语义粒度。

## 控制面上的区别

| 环节 | 本轮已触发的原生引擎路径 | 当前已有SP移植路径 |
|---|---|---|
| 谁启动拆分 | 父模型生成spawn/spawn_agent等原生工具调用，受各自提示政策影响 | Runtime从报告的frontier发Offer，再要求父端规划/接受后组织分支 |
| 分工表示 | 原生工具参数中的任务文字、文件范围和返回要求 | 除任务文字外，保留Offer身份、分支认领、范围/交付契约及收据 |
| 并行是否落地 | 创建子不保证重叠；Nanobot C011为两次wait=true的顺序委派 | DSH-SP C011有2路子回合重叠；需要逐题证据，不能用配置宽度代替实际重叠 |
| 上下文 | 依各原生runtime及工具的fresh/fork实现，不能跨Harness统一假定 | 按移植后端核验显式handoff、分支来源与继承；不能一概称全历史或KV共享 |
| 合流与验证 | 父通过原生工具结果继续工作，自行整合/验证 | 有sp_merge、回执、边界核对、根验证和完成协议，保留可定位的状态事件 |
| 当前决策器 | 本轮模型按实际提示选择；Codex有提醒，OpenCode有显式请求限制 | 既有移植登记为runtime-fixed-positive/forced_parallel，并非已验证的自适应最优价值判断 |

## 必须保留的限制

1. **不能把SP只概括成“强制多开几个Agent”。**有价值的区别在于对分支准入、上下文交接、写入边界、交付及父恢复的可验证控制；但这些机制是否真正减少错误、关键路径和重复工作，要另看同配置配对实验。
2. **也不能把SP说成已自动找到最优委派时机。**这轮已有移植把并行价值固定判正并采用forced_parallel；没有运行真实自适应价值预测器，相关注册明确写出。父规划存在不代表时机最优。
3. C011 SP审计中两个子都标`fork_provider=fork`，但`inherited_event_count=0`，同时有实际显式handoff收据。这里能证明fork路径与任务交接，不能据此证明完整父历史继承或物理KV-cache共享。Codex-SP的FullHistory路径是另一个移植实现，也不能自动套到DSH/Nanobot。
4. 原审计还保留frontier路径见证缺口等问题。协议字段存在不等于所有契约都被正确验证，不能删掉失败和缺失证据后只展示成功链路。
5. DSH-SP历史选取还有部分题取较高reward、预算与E2E入口差异。它与本轮Luna结果不能组成无偏的同模型同预算SP消融。

## 当前可以得出的结论

**原生委派和SP可以拆出相同的业务子任务；SP的可检验差异主要在运行时触发、契约化交付和并行合流控制。**Nanobot C011尤其说明“2个子Agent”与“2路实际并行”不同。要论证SP的额外价值，应在同模型、同提示许可、同预算下比较实际关键路径重叠、父等待、重复验证、合并冲突和最终质量，而不能只比较创建率。

[本轮完整trace](TRACE.md) · [原生提示条件](CONDITIONS.md) · [DSH-SP历史报告](https://github.com/xi474/benchmark/blob/release/results/upstream59-v21-dsh-sp-vs-native-20261128/README.md) · [SP移植及历史选择边界](https://github.com/xi474/benchmark/blob/release/results/upstream59-deepseek-latte-dshsp-nanobotsp-summary-20261129/DeepSeek-LATTE%E4%B8%8EDSH-SP%E5%8F%8ANanobot-SP%E5%AE%8C%E6%95%B4%E6%B1%87%E6%80%BB-20261129.md)
