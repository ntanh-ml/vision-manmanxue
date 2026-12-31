# EP11 規則與深度學習｜Rules vs. Deep Learning

影片 Video：即將上架 · [English below](#english)

> **模擬資料（示意），非工廠實測數據。**

## 抓瑕疵，什麼時候寫規則就夠，什麼時候才需要深度學習？

產線要抓產品瑕疵，常見有兩種教法：一種是「寫規則」，人先用一句話說清楚瑕疵長什麼樣子，再把它變成程式裡的數字門檻；另一種是「深度學習」，給神經網路很多標好答案的照片，讓它自己找差別。`notebook.ipynb` 以模擬瓶蓋照片為例，讓兩種做法看一模一樣的照片、考同一份沒看過的新照片考卷，比較三個漸進實驗：

- **簡單題（瓶蓋有沒有蓋好）**：沿用 EP01 的模擬瓶蓋（400 張、燈光 85%–110%），只看亮區面積與角度的規則檢查。
- **細裂痕題（64 × 64 像素瓶蓋表面）**：正常照片裡有灰塵、淡淡紋路、印字與反光，瑕疵照片多了一條細細的裂痕。比較「先扣掉局部背景再量最長暗線（在訓練照片上找門檻與長度）」的規則，以及「小型 3 層卷積神經網路（每次教 3 組隨機種子取平均）」，在 20、50、100、200、500、1,000 張訓練照片下，於同一份 1,000 張新照片上的表現。
- **多出正常「合模線」的新款瓶蓋**：七成瓶蓋多了一條又直又長的正常合模線，在 50、200、1,000 張新照片下比較「重調原本規則」、「再加一條『夠彎』條件的規則」與「不改程式、只用新照片重學的神經網路」。

（結果僅適用於這批模擬資料；換成實際產線的產品、不同的規則寫法或其他網路架構，表現都可能不同，上線前請用自己的資料重新比較。）

**執行**（共用環境見[上一層 README](../README.md)）：打開 `notebook.ipynb`，從頭執行。結果寫在 `data/m11.json`，範例圖存在 `hinh/mau_nut.png` 與 `hinh/mau_khuon.png`。

先猜猜看：找瓶蓋上的細裂痕時，如果兩邊都只給 50 張照片來準備，再用 1,000 張沒看過的新照片來考，寫規則和深度學習，哪一邊答對得比較多，還是差不多？

## 結果

![模擬影像：左下：找細裂痕。右下：換成有合模線的新瓶蓋。](hinh/m11.png)

*模擬影像。左下：找細裂痕。右下：換成有合模線的新瓶蓋。*

- 簡單題（有沒有蓋好）：規則 400 / 400 全對，不需要深度學習。
- 細裂痕，50 張照片：規則 99.5%，神經網路 92.7%。到 1,000 張時是 99.9% 對 99.4%，差不多。
- 換成有合模線的新瓶蓋，1,000 張照片：只重調門檻的規則 68.6%，多加一條「夠彎」條件的規則 89.0%，神經網路 94.0%。只有 50 張時，神經網路只有 64.8%。

答案：50 張時，寫規則答對得比較多。照片夠多、正常的樣子又變複雜時，神經網路才領先。

數字取自 [`data/m11.json`](data/m11.json)，只適用於這組模擬。

## English

When inspecting products for defects, there are two main approaches: writing an explicit rule (turning a human description into numeric thresholds) or training a deep learning model from labeled images. Using simulated bottle-cap images, `notebook.ipynb` puts both methods on the exact same training and unseen test sets across three experiments:

- **Simple cap-seating check**: 400 simulated caps from EP01 under 85%–110% lighting checked by bright-area and tilt-angle rules.
- **Fine crack detection (64 × 64 px cap surface)**: normal caps contain dust, subtle texture, short printed marks, and glare; defective caps add a fine jagged crack. A rule-based detector (local median background subtraction followed by longest dark connected component, with threshold and length tuned on the training split) is compared against a small 3-layer convolutional neural network (averaged over 3 random seeds) across 20 to 1,000 training images, evaluated once on 1,000 unseen test images.
- **New cap batch with a normal mold line**: 70% of caps in both classes now carry a straight, long mold line. Across 50, 200, and 1,000 new training images, the notebook compares retuning the original rule, adding a curvature condition, and retraining the unchanged network from scratch.

Results apply only to this simulated dataset; real production parts, alternative rules, or different network architectures should be benchmarked on your own data. Open `notebook.ipynb` and run all cells; results are saved to `data/m11.json` and sample grids to `hinh/mau_nut.png` and `hinh/mau_khuon.png`.

### Results

*Simulated images, figure above. Bottom left: crack detection. Bottom right: the new caps with a mold line. Blue = hand-written rule, orange = neural network.*

- Easy task (is the cap seated?): the rule got 400 of 400. No deep learning needed.
- Fine cracks with 50 images: rule 99.5%, network 92.7%. With 1,000 images: 99.9% vs. 99.4%, about the same.
- New caps with a mold line, 1,000 images: retuned rule 68.6%, rule plus a curvature condition 89.0%, network 94.0%. With only 50 images the network got 64.8%.

Numbers come from [`data/m11.json`](data/m11.json) and apply to this simulation only.
