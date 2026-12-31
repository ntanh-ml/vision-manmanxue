# EP15 漏檢和過殺｜Missed Defect vs. False Reject

影片 Video：即將上架 · [English below](#english)

> **模擬資料（示意），不良率、可疑分數分布與損失倍數皆為程式假設值，非實際工廠量測。**

## 機器說不良，一百次裡到底有幾次是真的？

當產線上的壞瓶非常稀少時，即使一台機器看起來很準，警報裡仍可能有大量其實是好瓶的誤報。`notebook.ipynb` 用三段可以重跑的模擬，把「漏檢」（Missed defect）與「過殺」（False reject）換成現場決策的數字：

- **不良率決定警報可信度**：比較不良率從 `0.1%` 到 `20%` 時，同一台「壞瓶抓得到 99%、好瓶只冤枉 1%」的機器，每次叫不良有多高比例是真的壞瓶（並用五百萬瓶亂數模擬驗證公式）。
- **門檻照損失比例來定**：以假設的可疑分數分布（好瓶 `N(0, 1)`、壞瓶 `N(3.2, 1)`），在二十萬瓶上找總損失最低的門檻，再到另一批二十萬瓶上一次計分；比較「最省錢」、「硬要抓到 99.9%」與「把過殺壓到 0.1%」的總損失差異，並看漏檢代價是過殺的 `10`、`50`、`200` 倍時最佳門檻怎麼移動。
- **驗收與三的法則（Rule of three）**：計算一台其實會漏 `1%` 的機器，在測試 `30`、`100`、`300`、`1,000` 個壞瓶時「一個都沒漏」的機率 `0.99^n`，以及零漏檢時 `3 ÷ 測過的壞瓶數` 所對應的 `95%` 信心上限。

（圖中比例、分數分布與成本倍數皆為程式模擬的假設值，僅供理解觀念；實際導入產線時請換成現場的真實不良率、檢驗分數與損失金額重新評估。）

**執行**（共用環境見[上一層 README](../README.md)）：打開 `notebook.ipynb`，從頭執行。結果寫在 `data/m15.json`。

先猜猜看：假設一萬瓶裡只有五十瓶是壞的，機器壞瓶抓得到 99%、好瓶只冤枉 1%；當它叫了一百次不良，有幾次是真的壞瓶？（① 99 次 ② 66 次 ③ 33 次）

## 結果

![模擬資料：門檻太低會誤剔很多好瓶，太高會漏掉壞瓶；總損失最低點在 2.05。](hinh/m15.png)

*模擬資料。門檻太低會誤剔很多好瓶，太高會漏掉壞瓶；總損失最低點在 2.05。*

- 答案：③。一萬瓶裡抓到 49.5 瓶真的壞瓶，也冤枉 99.5 瓶好瓶，所以警報只有 33.2% 是真的。不良率 0.1% 時只剩 9%，1% 時是 50%。
- 漏掉一瓶算 50 倍損失時（另外 20 萬瓶、999 瓶壞的）：

| 門檻怎麼定 | 漏檢 | 過殺 | 總損失 |
|---|---|---|---|
| 總損失最低 | 136 | 4,069 | 10,869 |
| 硬要抓到 99.9% | 1 | 77,811 | 77,861 |
| 過殺壓到 0.1% | 464 | 211 | 23,411 |

- 驗收：會漏 1% 的機器，測 100 個壞瓶還有 36.6% 的機會一個都沒漏，測 300 個只剩 4.9%。

數字取自 [`data/m15.json`](data/m15.json)，只適用於這組模擬。

## English

When defects are rare on a production line, even a seemingly accurate inspection system can produce mostly false alarms. `notebook.ipynb` walks through three reproducible simulations translating missed defects and false rejects into shop-floor decisions:

- **Base rate and alarm reliability**: computes how often an alarm is a true defect for a 99% detection / 1% false-reject inspector across defect rates from `0.1%` to `20%` (cross-checked with a 5-million-bottle simulation).
- **Cost-based threshold selection**: simulates good (`N(0, 1)`) and defective (`N(3.2, 1)`) anomaly scores on 200,000 validation bottles to pick the minimum-cost threshold and evaluates once on 200,000 unseen test bottles—comparing the lowest-cost threshold against forcing 99.9% detection or 0.1% false reject, and showing how the optimal threshold shifts at `10×`, `50×`, and `200×` miss-to-false-reject cost ratios.
- **Acceptance testing and the rule of three**: computes `0.99^n` (the chance a 1%-miss machine passes with zero misses across `n = 30, 100, 300, 1,000` defective samples) alongside the `3 / n` upper bound at 95% confidence when zero misses occur.

All rates, score distributions, and cost ratios are simulated assumptions for illustration (not factory measurements). Open `notebook.ipynb` and run all cells; outputs are written to `data/m15.json`.

### Results

*Simulated data, figure above. A low threshold rejects many good bottles (blue); a high one misses defects (orange, ×50). Total cost (black) is lowest at 2.05.*

- Of 10,000 bottles, the machine flags 49.5 real defects and 99.5 good ones, so only 33.2% of alarms are real. At a 0.1% defect rate it is 9%; at 1%, 50%.
- With a miss costing 50 times a false reject (another 200,000 bottles, 999 defective):

| How the threshold is set | Missed | False rejects | Total cost |
|---|---|---|---|
| Lowest total cost | 136 | 4,069 | 10,869 |
| Force 99.9% detection | 1 | 77,811 | 77,861 |
| Hold false rejects at 0.1% | 464 | 211 | 23,411 |

- Acceptance: a machine that misses 1% still has a 36.6% chance of missing none in 100 defects, and 4.9% in 300.

Numbers come from [`data/m15.json`](data/m15.json) and apply to this simulation only.
