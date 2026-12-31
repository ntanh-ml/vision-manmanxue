# EP10 模板比對｜Template Matching

影片 Video：即將上架 · [English below](#english)

> **模擬資料（示意），非工廠實測數據。**

## 標籤貼歪了，程式怎麼找到它？什麼時候會說「沒有記號」？

模板比對（Template Matching）的做法很直覺：先從一張好的標籤剪下一小塊定位記號當模板，再拿到新照片上從左上角一格一格滑過去比對，算出整張照片的相似度分數地圖；最後設一個門檻，決定這張照片到底有沒有記號。`notebook.ipynb` 以模擬平面標籤（60 × 40 mm、兩側各一個 8 mm 圓形十字定位記號、搭配文字、條碼與干擾方框，模板 80 × 80 像素）為例，用 OpenCV 的 `cv2.matchTemplate` 在正常光線、燈光忽明忽暗（亮度 45%–110%）、標籤旋轉（±15° 以內）以及漏印記號四種情境下（每組 200 張有記號 + 200 張漏印），比較三種做法：

- **直接相減（`TM_SQDIFF`）**：把兩塊影像逐格相減看差異，燈光一變分數就會跟著大幅波動。
- **扣掉平均亮度並拉齊明暗幅度（`TM_CCOEFF_NORMED`）**：只比形狀、不怕亮度變化，但只用單一角度的模板時，標籤一轉分數就會下降。
- **加上旋轉模板組（−30° 到 +30°，每 5° 一個，共 13 個）**：一次比對整組模板，同時維持過濾漏印的能力，並用找到的兩個記號反推標籤傾斜角度（200 張 ±10° 測試）。

**執行**（共用環境見[上一層 README](../README.md)）：打開 `notebook.ipynb`，從頭執行。結果寫在 `data/m10.json` 與 `data/m10_quet.json`。

先猜猜看：滿分是 1，標籤貼正時相似度分數大約 0.99；如果只用一個沒轉過的模板，標籤才轉了 8 度，這個分數會幾乎沒變、明顯往下降，還是直接掉到接近 0？

## 結果

![模擬影像：單一模板的相似度分數：貼正 0.988，轉 8° 掉到 0.757。](hinh/m10.png)

*模擬影像。單一模板的相似度分數：貼正 0.988，轉 8° 掉到 0.757。*

有記號時，程式正確說「有」的比例（每種 200 張）：

| 做法 | 燈光忽明忽暗 | 旋轉 ±15° 以內 |
|---|---|---|
| 直接相減 | 60.5% | 60% |
| 正規化比對，單一模板 | 100% | 67.5% |
| 正規化比對，13 個旋轉模板 | 100% | 100% |

- 答案：明顯往下降。轉 8° 剩 0.757，轉 30° 剩 0.567。
- 用兩個記號反推傾斜角度：誤差中位數 0.031°，最大 0.103°。

數字取自 [`data/m10.json`](data/m10.json)，只適用於這組模擬。

## English

Template matching slides a small reference patch cut from a good label across each new image to build a similarity score map, then applies a score threshold to decide whether the fiducial mark is present. Using a simulated flat label (60 × 40 mm with two 8 mm circular crosshair marks, text, barcode, distractor squares, and an 80 × 80 px template), `notebook.ipynb` evaluates OpenCV's `cv2.matchTemplate` across normal lighting, varying brightness (45%–110%), label rotation (within ±15°), and missing-mark cases (200 positive + 200 missing-mark images per condition). It compares raw squared difference (`TM_SQDIFF`), normalized cross-correlation (`TM_CCOEFF_NORMED`), and a 13-template rotated bank (−30° to +30° every 5°), and estimates label tilt angle from the two detected marks across 200 labels within ±10°. Open `notebook.ipynb` and run all cells; results are saved to `data/m10.json` and `data/m10_quet.json`.

### Results

*Simulated images, figure above. Similarity with a single template: 0.988 when straight, 0.757 after an 8° turn.*

Share of labels with a mark that were correctly reported as having one (200 images per case):

| Method | Varying light | Rotated within ±15° |
|---|---|---|
| Raw difference | 60.5% | 60% |
| Normalised, single template | 100% | 67.5% |
| Normalised, 13 rotated templates | 100% | 100% |

- The single-template score falls to 0.757 at 8° and 0.567 at 30°.
- Tilt angle from the two marks: median error 0.031°, largest 0.103°.

Numbers come from [`data/m10.json`](data/m10.json) and apply to this simulation only.
