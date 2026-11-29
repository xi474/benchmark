# GPT-6 Luna low · 五套Harness × 59题完整报告与全部trace

DSH、Codex、OpenCode、Nanobot、新版LATTE；295个最终题位全部有正式评分，19次基础设施补跑已完成。各套保留本批登记策略，**Codex含自定义可选委派提醒，不是上游默认提示组**；实际出站openai/gpt-6-luna、reasoning.effort=low；LangGraph本轮未跑。

[完整报告与59×5矩阵](report/README.md) · [全部314次trace](TRACE.md) · [Nanobot/OpenCode委派解释](DELEGATION.md) · [原生条件与Codex更正](CONDITIONS.md) · [自主委派与SP区别](SP-COMPARISON.md) · [最终295格CSV](report/selected295.csv) · [314次历史CSV](report/attempt-history314.csv) · [审计证书](report/completion-audit.json)

![完整结果矩阵](report/summary-matrix.png)

![质量对比](report/quality-comparison.png)

## 补跑与异常保留

- 原九次补跑覆盖LATTE空回复、传输超时与余额中断；十次额外补跑仅为五套各C011/MS30起始contract编号不一致。最新登记合格结果逐题替换，不选较高分；原始分数与trace全部保留。
- 历史起始文件错误的精确Docker/cache/拷贝机制未复现。十次补跑的模型前哈希已经正确，守卫未实际写入恢复；离线故意污染fixture另验证了恢复路径。不改题目、verifier、原生提示、权限或任务图。
- Codex C074保留六轮重复调用防循环终态及正式严格通过评分，不能称正常退出。
- 历史未知两笔：[LATTE MP13超时、Nanobot MP22 HTTP402](unknown-usage-records.json)，始终记未知；最新选定结果未知0。
- 314次全部历史：9017发送、9015结算、未知2、在途0。已结算usage×冻结参考费率估算USD4.22715705，非账单，未知请求不补0。主表仅计选定295次。
- DSH23/59题创建54子ID，Codex40/59题82子ID，Nanobot1/59题2子ID，OpenCode0/59。LATTE固定Worker59/59题有响应，174个题内活跃角色累计；创建和固定Worker不等同净并行收益。

## 下载与复核

[Tokens/cache/E2E与指标JSON](report/metrics.json) · [汇总CSV](report/summary.csv) · [十格补跑前后](report/input-recovery-pairs.json) · [原九格补跑前后](historical-pre-input-recovery/retest-pairs.json) · [旧暂定报告](historical-pre-input-recovery/README.md)

[主图SVG](report/summary-matrix.svg) · [质量图SVG](report/quality-comparison.svg) · [全部trace清单](trace-manifest.json)

所有tar.zst均含源文件SHA256、发布副本SHA256、变更说明与省略项清单。原评分的内容哈希与源文件逐字一致；压缩会话、数据库及嵌套产物均先检查再发布。脱敏仅作用于发布副本，WSL原件未修改。模型请求/响应及opaque加密推理字段保留，密钥和临时本地代理凭据移除。

压缩包采用tar.zst固实压缩以无损消除重复上下文；解压后仍是完整逐文件trace。可使用新版7-Zip，或Linux的`tar --zstd -xf 文件.tar.zst`。每个包的成员哈希已与脱敏后的ZIP暂存归档逐项比对，转换不丢弃内容。

report/manifest-sha256.json与historical-pre-input-recovery/manifest-sha256.json保留的是原本地报告快照清单；发布副本因路径脱敏而变化，发布文件校验以根目录SHA256SUMS.json为准。

用户最新指令：Codex无自定义提醒组暂不启动，可能更换模型。当前仅离线准备，新组新增付费试次0；本报告只记录已完成的旧提示条件，不将未启动新组混入统计。
