# Nanobot＋SP · Qwen 与 GLM 的 Upstream59 逐题结果

Upstream59 v2.1.0 · 2026-11-30 整理。每个模型 59 个选定正式试次，共 118 行。 [全量 CSV](results.csv) · [冻结题目来源](../../TASKS.md) · [来源和口径登记](manifest.json)

按冻结目录登记的原始上游数据集和版本分组。点击表内数据集可查看两组逐题结果与 JSON。

| 数据集 | 模型 | 严格通过 | API 通过 | Reward | 平均完整 E2E（秒） | 总 tokens | 估算费用（元） |
|---|---|---:|---:|---:|---:|---:|---:|
| 全部 59 题 | Qwen3.8-Max（关闭推理） | 33/59 | 711/803 | 98.866467/138 | 320.79 | 39,926,594 | 127.6796 |
| 全部 59 题 | GLM-5.3（推理 low） | 46/59 | 763/803 | 116.676740/138 | 333.81 | 26,269,431 | 87.6644 |
| [GAIA2 公开 mini / validation](datasets/gaia2-mini-validation/README.md) | Qwen3.8-Max（关闭推理） | 3/8 | 137/166 | 9.350975/16 | 291.26 | 5,864,205 | 18.9425 |
| [GAIA2 公开 mini / validation](datasets/gaia2-mini-validation/README.md) | GLM-5.3（推理 low） | 7/8 | 165/166 | 14.968750/16 | 270.71 | 2,764,607 | 10.4121 |
| [MS-Eval](datasets/ms-eval/README.md) | Qwen3.8-Max（关闭推理） | 6/10 | 88/101 | 21.984821/30 | 392.41 | 6,754,118 | 21.3897 |
| [MS-Eval](datasets/ms-eval/README.md) | GLM-5.3（推理 low） | 7/10 | 90/101 | 23.571428/30 | 433.03 | 4,889,016 | 17.4471 |
| [SWE-bench Pro](datasets/swe-bench-pro/README.md) | Qwen3.8-Max（关闭推理） | 8/12 | 91/105 | 22.051283/29 | 318.57 | 5,811,240 | 19.4194 |
| [SWE-bench Pro](datasets/swe-bench-pro/README.md) | GLM-5.3（推理 low） | 8/12 | 93/105 | 22.967949/29 | 302.12 | 4,977,500 | 15.7332 |
| [SWE-bench Pro V2](datasets/swe-bench-pro-v2/README.md) | Qwen3.8-Max（关闭推理） | 5/7 | 112/124 | 11.195188/14 | 303.96 | 5,792,839 | 16.5220 |
| [SWE-bench Pro V2](datasets/swe-bench-pro-v2/README.md) | GLM-5.3（推理 low） | 7/7 | 124/124 | 14.000000/14 | 306.08 | 2,809,249 | 9.5066 |
| [SWE-bench Verified](datasets/swe-bench-verified/README.md) | Qwen3.8-Max（关闭推理） | 4/7 | 116/118 | 10.813036/14 | 311.54 | 4,561,164 | 15.0887 |
| [SWE-bench Verified](datasets/swe-bench-verified/README.md) | GLM-5.3（推理 low） | 5/7 | 115/118 | 11.745536/14 | 317.21 | 3,261,492 | 10.9839 |
| [Terminal-Bench](datasets/terminal-bench/README.md) | Qwen3.8-Max（关闭推理） | 1/4 | 75/83 | 4.473003/8 | 352.52 | 4,160,355 | 13.1480 |
| [Terminal-Bench](datasets/terminal-bench/README.md) | GLM-5.3（推理 low） | 4/4 | 83/83 | 8.000000/8 | 383.80 | 2,486,845 | 7.6666 |
| [Terminal-Bench 2.0](datasets/terminal-bench-2.0/README.md) | Qwen3.8-Max（关闭推理） | 3/6 | 57/62 | 9.551732/13 | 260.39 | 3,403,254 | 11.8359 |
| [Terminal-Bench 2.0](datasets/terminal-bench-2.0/README.md) | GLM-5.3（推理 low） | 4/6 | 56/62 | 9.673077/13 | 324.65 | 3,576,449 | 10.3994 |
| [Terminal-Bench 4.1](datasets/terminal-bench-4.1/README.md) | Qwen3.8-Max（关闭推理） | 3/5 | 35/44 | 9.446429/14 | 313.71 | 3,579,419 | 11.3335 |
| [Terminal-Bench 4.1](datasets/terminal-bench-4.1/README.md) | GLM-5.3（推理 low） | 4/5 | 37/44 | 11.750000/14 | 345.48 | 1,504,273 | 5.5154 |

## 试次与评分口径

- Qwen 使用已发布三组报告中的新版 Nanobot＋SP，59 题均为 Qwen3.8-Max 关闭推理。 [原生与两版对照](../upstream59-v21-nanobot-sp-qwen-three-arm-20261129/README.md)
- GLM 使用 GLM-5.3 推理 low，沿用 20 题 v1 正常发布的结果，首轮 v2 实测 20 题，续跑 v3 实测 19 题。MP07、MP10、MP12、MP13 采用暂停后的 v3 补跑结果。
- GLM 沿用的 20 题为 C007、C008、C009、C011、C031、C039、C056、C062、C066、C067、C068、C069、C077、C079、MP02、MP03、MP04、MP05、MP06、MP09。
- GLM 的 C049 正式公开与严格检查均通过、API 8/8、Reward 2/2，宿主拒绝发布。Qwen 的 MP04 达到迭代轮次上限，宿主拒绝发布，保留正式评分。两组 C049 均使用增强公开规格，正式评分沿用冻结版本。
- Reward 采用 `delivery-bonus-50-v1`。通过完整性后，严格通过和登记核心检查通过率各占 50%，按冻结难度加权。API 统计冻结 A 类核心转换检查。逐题 JSON 列出登记检查 ID 和通过状态。
- E2E 从该题运行器启动到正式评分结束。费用根据选定试次的命中输入、未命中输入和输出 token 估算。Qwen 每百万分别为 ¥1.50、¥12、¥36，沿用已发布目录价口径。GLM 每百万分别为 ¥2、¥8、¥28。费用为参考费率估算。
