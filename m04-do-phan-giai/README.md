# EP04 解析度｜Spatial resolution

影片 Video：即將上架 · [English below](#english)

> **模擬資料，影像由程式產生（示意），非工廠照片。**

## 0.3 公釐的瑕疵，相機要幾個像素才看得到？

選工業相機時，常問「解析度要多高」，其實是在問：想檢查的瑕疵在影像裡佔了幾格像素？`notebook.ipynb` 以瓶蓋上 0.3 mm 的暗點為例，分成三段模擬測試：

- **只問「有沒有」**：維持 0.3 mm 的暗點與乾淨瓶蓋，調整每格像素代表的公釐數，讓瑕疵從 1 格測到 8 格（另加一組 3 格但鏡頭失焦模糊約 8.2 像素）。每種設定先用 200 個乾淨瓶蓋訂門檻（驗證集誤報 1%），再用新的 200 個有瑕疵與 200 個乾淨瓶蓋測試。
- **還要「量大小」**：加入體積更小（0.15 mm）但顏色更黑的灰塵，規定「0.3 mm 瑕疵剔除、小灰塵放行」，不能只看暗度，改量等效直徑。同樣測試 1 到 8 格以及 3 格失焦（各 200 張瑕疵與 200 張灰塵），觀察分辨準確率與失焦對量測尺寸的影響。
- **反推相機規格**：固定視野 144 mm 與瑕疵 0.3 mm，計算瑕疵佔 2 到 6 格分別需要多少水平像素，並比較「換更高像素相機」與「縮小視野」兩種做法。

**執行**（共用環境見[上一層 README](../README.md)）：打開 `notebook.ipynb`，從頭執行。結果寫在 `data/m04.json`，範例影像寫在 `hinh/`。

先猜猜看：當 0.3 公釐的黑點只佔 1 個像素、瓶蓋背景很乾淨時，200 個有黑點的瓶蓋裡，程式大概抓得到幾成？是三成、六成，還是全部？

## 結果

![模擬影像：上排是 0.3 mm 瑕疵，下排是 0.15 mm 灰塵；1 個像素時兩者幾乎一樣。](hinh/m04.png)

*模擬影像。上排是 0.3 mm 瑕疵，下排是 0.15 mm 灰塵；1 個像素時兩者幾乎一樣。*

| 0.3 mm 佔幾格 | 1 | 1.5 | 2 | 3 | 4 | 5 | 6 | 8 |
|---|---|---|---|---|---|---|---|---|
| 分對瑕疵和灰塵 | 64.2% | 75.5% | 85% | 99% | 100% | 99.8% | 98.8% | 99.5% |

- 只問「有沒有」：背景乾淨時，1 格就抓到 200 / 200。猜猜看的答案是全部。
- 還要分辨大小：在這組模擬裡，3 格起就有大約 99%。同樣 3 格但失焦，只剩 80%。
- 視野 144 mm 時，瑕疵要佔 3 格需要水平 1,440 像素，佔 5 格需要 2,400 像素。

數字取自 [`data/m04.json`](data/m04.json)，只適用於這組模擬。

## English

Choosing camera resolution comes down to how many pixels the target defect covers. Using synthetic top-view bottle-cap images with a 0.3 mm dark spot, `notebook.ipynb` runs three experiments: detecting the defect across 1 to 8 pixels per defect width (plus a defocused 3-pixel case with an 8.2-pixel blur circle), calibrating thresholds on 200 clean caps at 1% validation false-positive rate and testing on 200 defective + 200 clean caps; distinguishing 0.30 mm lighter defects from 0.15 mm darker dust by equivalent diameter across 1 to 8 pixels and under defocus (200 + 200 test images each); and back-calculating the required horizontal sensor pixels for a 144 mm FOV (or shrinking FOV instead of upgrading the camera). Open `notebook.ipynb` and run all cells; outputs go to `data/m04.json` and `hinh/`.

### Results

*Simulated images, figure above. Top: 0.3 mm defect. Bottom: 0.15 mm dust. At 1 pixel they look almost the same.*

| Pixels across 0.3 mm | 1 | 1.5 | 2 | 3 | 4 | 5 | 6 | 8 |
|---|---|---|---|---|---|---|---|---|
| Defect vs. dust correct | 64.2% | 75.5% | 85% | 99% | 100% | 99.8% | 98.8% | 99.5% |

- "Is there a spot?" On a clean cap, 1 pixel already caught 200 of 200.
- "Defect or dust?" In this simulation accuracy was about 99% from 3 pixels up; the same 3 pixels out of focus gave 80%.
- For a 144 mm field of view, 3 pixels per defect needs 1,440 pixels across; 5 pixels needs 2,400.

Numbers come from [`data/m04.json`](data/m04.json) and apply to this simulation only.
