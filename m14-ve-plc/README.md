# EP14 結果送回 PLC｜From Camera to PLC

影片 Video：即將上架 · [English below](#english)

> **模擬資料（示意），電腦處理時間與延遲皆為程式假設值，非實際工廠量測。**

## 相機都看對了，為什麼氣缸還是會推錯瓶子？

在產線上，相機拍完照片、電腦算出結果、再送回 PLC 控制後面的氣缸，中間還隔著幾瓶的距離。`notebook.ipynb` 在一條模擬輸送帶上（每 0.5 秒一瓶，相機到氣缸隔 4 瓶、共 2 秒，5,000 瓶中 3% 為壞瓶，假設相機本身 100% 看對），觀察電腦偶爾變慢時三種交接做法的差別：

- **移位暫存器與不帶編號**：平常算一張照片約 0.12 秒（標準差 0.03 秒），但有 3% 的照片會因電腦忙碌多花 0.4–2.6 秒，而且一張一張排隊處理。沒有編號時，結果晚到就會寫進錯的格子。
- **幫照片與瓶子加上編號**：觸發當下就分配編號，結果帶著編號送回 PLC，就能對應回原本那一瓶；只有晚到超過 2 秒、瓶子已經過了氣缸的結果來不及處理。
- **沒結果怎麼辦與 16 位元編號上限**：比較「沒結果當良品」與「沒結果就剔除」在漏檢與多推好瓶子之間的取捨，最後也示範有正負號 16 位元整數在 `32767 + 1` 時的溢位（在 NumPy `int16` 與部分 PLC 指令上的行為並不相同，需要雙方事先約好循環範圍）。

（圖中延遲與數據皆為程式模擬的假設值，僅用來示範交接時序與風險；實際產線部署時請依現場設備實測延遲，並與 PLC 端明確約定編號範圍與逾時規則。）

**執行**（共用環境見[上一層 README](../README.md)）：打開 `notebook.ipynb`，從頭執行。結果寫在 `data/m14.json`。

先猜猜看：每半秒一瓶，有一張壞瓶的照片花了一秒多才算完；如果 PLC 只會把結果寫進剛拍完的那一瓶，這個壞結果最後會寫到哪一瓶？（① 壞的那一瓶 ② 後面第二瓶 ③ 沒有寫進去）

## 結果

![模擬資料：橘色是漏掉的壞瓶，藍色是被誤剔的好瓶。](hinh/m14.png)

*模擬資料。橘色是漏掉的壞瓶，藍色是被誤剔的好瓶。*

| 做法 | 漏掉壞瓶（共 156） | 誤剔好瓶 |
|---|---|---|
| 沒有編號 | 17 | 4 |
| 有編號 | 7 | 0 |
| 有編號，沒結果就剔除 | 0 | 119 |

- 答案：②。例如第 3386 瓶的結果晚了 1.05 秒，寫到第 3388 瓶去了。
- 最後一種做法不漏，代價是多推掉 119 瓶好的，要不要這樣做是取捨。
- 每秒 2 瓶，16 位元編號約 4.55 小時就會超過 32,767。

數字取自 [`data/m14.json`](data/m14.json)，只適用於這組模擬。

## English

On a production line, the camera inspects upstream while the reject cylinder sits several bottles downstream. `notebook.ipynb` simulates 5,000 bottles on a conveyor (0.5 s per bottle, 4 bottles / 2.0 s from camera to cylinder, 3% defective, assuming 100% camera accuracy) to isolate what happens when the vision PC occasionally stalls:

- **Shift register without IDs**: typical processing takes ~0.12 s, but 3% of frames add a 0.4–2.6 s stall in a FIFO queue. Without bottle IDs, a delayed result is written to the wrong slot.
- **Tagging each frame and bottle with an ID**: attaching a shared sequence number at trigger time lets the PLC match late results back to the right bottle, leaving only results that arrive after the bottle has already passed the cylinder.
- **Timeout policy and 16-bit counter wraparound**: compares treating missing results as good vs. rejecting on timeout (missed defects vs. good bottles pushed), and demonstrates signed 16-bit integer overflow at `32767 + 1` (where PC `int16` and PLC instructions may behave differently unless both sides agree on an explicit wrap range).

All delays and counts are simulated for illustration (not factory measurements). Open `notebook.ipynb` and run all cells; outputs are written to `data/m14.json`.

### Results

*Simulated data, figure above. Orange: defects missed. Blue: good bottles rejected. From top: no IDs; with IDs; with IDs and reject on timeout.*

| Method | Defects missed (of 156) | Good bottles rejected |
|---|---|---|
| No IDs | 17 | 4 |
| With IDs | 7 | 0 |
| IDs + reject on timeout | 0 | 119 |

- Without IDs, the result for bottle 3386 arrived 1.05 s late and was written to bottle 3388.
- The last method misses nothing but throws away 119 good bottles; whether that is worth it is a trade-off.
- At 2 bottles per second, a signed 16-bit ID passes 32,767 after about 4.55 hours.

Numbers come from [`data/m14.json`](data/m14.json) and apply to this simulation only.
