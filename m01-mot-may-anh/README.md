# EP01 機器視覺是什麼｜What is machine vision?

影片 Video：即將上架 · [English below](#english)

> **模擬資料，影像由程式產生（示意），非工廠照片。**

## 一台相機，怎麼決定這一瓶要不要剔除？

把一條瓶裝線的瓶蓋檢查拆成五站：**打光 → 鏡頭 → 相機 → 程式 → PLC 氣缸**。notebook 用程式產生 300 瓶模擬影像（240 瓶良品、30 瓶沒有瓶蓋、30 瓶瓶蓋歪了），跑同一支固定規則的檢查程式（中間 ±18 mm 檢查框、灰階門檻 110、角度容許 3°），每次只弄壞其中一站，記錄**過殺**（良品被推掉）與**漏檢**（不良品溜過去）的數量：

- **打光**：燈調暗一半，程式一行不改。
- **鏡頭**：對焦在 420 mm（瓶子在 480 mm），影像變糊。
- **相機**：晚拍 0.1 秒，瓶子隨輸送帶（300 mm/s）多跑 30 mm。
- **程式**：角度容許放寬到 10°。
- **PLC**：剔除訊號晚了一瓶。

**執行**（共用環境見[上一層 README](../README.md)）：打開 `notebook.ipynb`，從頭執行。結果寫在 `data/m01.json`，範例影像寫在 `hinh/`。

先猜猜看：只把燈調暗一半、程式一行都不改，240 瓶良品裡會有幾瓶被判成不良品？

## 結果

![模擬影像：上排良品、下排缺蓋；燈光減半之後，瓶蓋的灰階從 144 掉到 72，低於門檻 110。](hinh/m01.png)

*模擬影像。上排良品、下排缺蓋；燈光減半之後，瓶蓋的灰階從 144 掉到 72，低於門檻 110。*

| 只改一站 | 過殺（240 瓶良品） | 漏檢（60 瓶不良品） |
|---|---|---|
| 都正常 | 0 | 0 |
| 燈光減半 | **240** | 0 |
| 對焦跑掉 | 0 | 0 |
| 晚拍 0.1 秒 | **240** | 0 |
| 角度容許放寬到 10° | 0 | **30** |
| 剔除訊號晚一瓶 | **46** | **46** |

答案：240 瓶全部被判成不良品。程式沒有壞，是燈變了。

數字取自 [`data/m01.json`](data/m01.json)，只適用於這組模擬。

## English

A bottle-cap inspection line split into five stages: **lighting → lens → camera → program → PLC reject cylinder**. `notebook.ipynb` synthesizes 300 bottles (240 good, 30 missing-cap, 30 tilted-cap) and runs one fixed inspection rule (center ±18 mm ROI, gray-level threshold 110, 3° tilt limit). Each run breaks only one stage at a time—dimming the light by half, defocusing the lens, triggering 0.1 s late, loosening the angle rule to 10°, or delaying the PLC reject signal by one bottle—and counts false rejects and missed defects. Open `notebook.ipynb` and run all cells; results are written to `data/m01.json` and `hinh/`.

### Results

*Simulated images, figure above. Top row: good caps; bottom row: missing caps. With half the light, the cap's grey level drops from 144 to 72, below the threshold of 110.*

| One station changed | Good bottles rejected (of 240) | Defects missed (of 60) |
|---|---|---|
| Nothing | 0 | 0 |
| Light halved | **240** | 0 |
| Lens out of focus | 0 | 0 |
| Camera fires 0.1 s late | **240** | 0 |
| Angle tolerance widened to 10° | 0 | **30** |
| Reject signal one bottle late | **46** | **46** |

Numbers come from [`data/m01.json`](data/m01.json) and apply to this simulation only.
