# DeepSeek V4 Pro · Nanobot＋SP v3 的 Upstream59 结果

Upstream59 v2.1.0 · 普通模式 · 2026-12-01 收口（北京时间）。59 道冻结题各有一个 v3 正式结果，均已发布。

[更新后的 DeepSeek 十套配置总账](deepseek-harness-ledger.md) · [59 题结果 CSV](results.csv) · [补齐后的原生 59 题基线 CSV](native-baseline.csv) · [结果与口径登记](manifest.json)

## 按原始上游数据集分组

| 上游数据集 | 严格通过 | 核心 API | Reward | 平均完整 E2E（秒） | 总 tokens | 峰价估算 USD |
|---|---:|---:|---:|---:|---:|---:|
| 全部 59 题 | 42/59 | 751/803 | 113.140636/138 | 593.26 | 41,601,221 | 13.1237 |
| [GAIA2 公开 mini / validation](datasets/gaia2-mini-validation/README.md) | 5/8 | 151/166 | 12.245327/16 | 673.25 | 6,646,355 | 1.9866 |
| [MS-Eval](datasets/ms-eval/README.md) | 5/10 | 89/101 | 20.675481/30 | 584.54 | 5,801,057 | 2.2560 |
| [SWE-bench Pro](datasets/swe-bench-pro/README.md) | 10/12 | 97/105 | 25.275641/29 | 589.93 | 7,163,243 | 2.2212 |
| [SWE-bench Pro V2](datasets/swe-bench-pro-v2/README.md) | 7/7 | 124/124 | 14.000000/14 | 582.48 | 5,459,587 | 1.6155 |
| [SWE-bench Verified](datasets/swe-bench-verified/README.md) | 5/7 | 116/118 | 11.844286/14 | 651.66 | 5,382,258 | 1.6348 |
| [Terminal-Bench](datasets/terminal-bench/README.md) | 3/4 | 81/83 | 6.945946/8 | 593.28 | 3,482,198 | 0.9893 |
| [Terminal-Bench 2.0](datasets/terminal-bench-2.0/README.md) | 2/6 | 49/62 | 8.153955/13 | 483.72 | 4,618,599 | 1.3605 |
| [Terminal-Bench 4.1](datasets/terminal-bench-4.1/README.md) | 5/5 | 44/44 | 14.000000/14 | 555.52 | 3,047,924 | 1.0598 |

## 评分、计时与费用

- Reward 使用 delivery-bonus-50-v1，完整性通过后，严格通过和登记核心检查通过率各占 50%，再乘冻结难度权重。API 仅计冻结 A 类直接转换项。各任务 JSON 记录登记检查及其结果。

- 原生基线沿用 52 道已有题与 7 道完整性补跑（C011、C056、C062、MS12、MS23、MS30、MS42）。原生完整 E2E 取 Harbor 试次起止，v3 从单题运行器准备计至正式评分。C049 使用增强公开规格和检查，正式评分沿用冻结版本。新版 2,540 笔实际出站请求均显式关闭推理。原生归档记录 39 题为 disabled，20 道历史题为 none。

- 费用按已结算缓存命中输入、未命中输入、输出分别等价换算。统一峰价每百万分别为 USD 0.044、1.32、3.96。v3 的峰价等价总额为 USD 13.123677864，请求时段估算总额为 USD 6.561838932。均为模型费用估算。

- v3 使用六试次并发，HTTP 峰值为 4。2,540 笔模型请求全部结算，未知用量为 0。49 题共 98 个子 Agent 有实际模型请求。

[11 月 29 日原生与旧版 SP 对照](../upstream59-v21-nanobot-sp-vs-native-20261128/README.md) · [11 月 29 日 DeepSeek 历史总账与归档](../upstream59-deepseek-latte-dshsp-nanobotsp-summary-20261129/README.md) · [Qwen 与 GLM 逐题归档](../upstream59-v21-nanobot-sp-qwen-glm-by-dataset-20261130/README.md)
