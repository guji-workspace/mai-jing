# cv0.9.19-c2-g-577c2a-k2-sim-alt2

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 78 | 0.9.10 | 11-27 15:10 → 11-27 15:31 | 0.0 分 |
| invert_detect | 78 | 0.9.10 | 11-27 15:10 → 11-27 15:31 | 0.6 分 |
| border_detect | 78 | 0.9.10 | 11-27 15:21 → 11-27 15:35 | 12.1 分 |
| border_detect_gate | 78 | 0.9.10 | 11-27 15:22 → 11-27 15:35 | 1.6 分 |
| seal_detect | 78 | 0.9.10 | 11-27 15:22 → 11-27 15:35 | 0.7 分 |
| column_warp | 78 | 0.9.18 | 11-28 22:56 → 11-28 22:58 | 3.1 分 |
| column_band | 78 | 0.9.18 | 11-28 22:58 → 11-28 22:58 | 0.2 分 |
| column_end | 78 | 0.9.18 | 11-28 22:58 → 11-28 22:58 | 0.4 分 |
| column_geometry | 78 | 0.9.18 | 11-28 22:58 → 11-28 22:58 | 0.1 分 |
| row_segment | 78 | 0.9.18 | 11-28 22:58 → 11-28 23:01 | 5.1 分 |
| cell_shrink | 78 | 0.9.18 | 11-28 23:02 → 11-28 23:03 | 3.4 分 |
| cut_gate | 78 | 0.9.18 | 11-28 23:03 → 11-28 23:03 | 0.2 分 |
| glyph_match | 78 | 0.9.18 | 11-28 23:04 → 11-28 23:27 | 40.8 分 |
| rare_candidates | 78 | 0.9.18 | 11-28 23:27 → 11-28 23:28 | 2.5 分 |
| align_ref | 78 | 0.9.18 | 11-28 23:28 → 11-28 23:28 | 0.1 分 |
| context_decide | 78 | 0.9.18 | 11-28 23:28 → 11-28 23:28 | 0.1 分 |
| char_decide | 78 | 0.9.19 | 11-28 23:32 → 11-28 23:33 | 3.6 分 |
| decide_gate | 78 | 0.9.19 | 11-28 23:33 → 11-28 23:33 | 0.0 分 |

## 基本信息

- 册：2
- 存包：2026-11-29T07:38:52Z
- 基线（存包时该册的 main）：`cv0.9.16-c2-g-577c2a-k2-colnone`
- 包：`products/99k3i35yww/2/cv0.9.19-c2-g-577c2a-k2-sim-alt2`（1426 个文件，7.9 MB）；取回 `guji products pack fetch 2 --label cv0.9.19-c2-g-577c2a-k2-sim-alt2 --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.9.19 | 6fc829e88af7 | 2 | 35 | — | h1:3514:577c2a71f4a2797a | 99k3i35yww@main:1626464 |

## 册配置（存包时）

```yaml
id: "2"
volume: 2   # 11-27 用户定册号 1 位，第 2 册一开始就用新册名「2」（方案 Doc 册号位数统一）
cv_version: "0.9.19"   # 11-29 升 0.9.19（#2169 照录异体、#2175 拦新字体）；0.9.18（sim 模型表行 #2166、alt_inherit_rare #2165）； 11-28 升 0.9.16（列级无参照 #2018、char_decide 改名）；11-27 开跑用 0.9.10＋底库 b35
corpus: 2   # 11-28 书库 v2（加第2册补文本 maijing_kanripo_sbck_2.txt；CV0 定，第1册仍钉 1）
title: "脈經 第2冊"
raw_dir: data_full/02
raw_pattern: "{page}.png"
dev_set: [20, 21, 40, 41]
# 不少页无界行，竖线走网格；列距实测 192（12 列框宽约 2300，2026-11-17 全书量）
column_grid: true
col_pitch: 192

# 11-27 第2册 10 页小样（实正文 7 页）：vline_track 开 送审 125、关 94；p24（双行小注密集页）开时 1、2 列整列列线错位成乱码，关后读对。同 01 册关掉。
params:
  border_detect:
    vline_track: false
  # YOLO 整列备选格表按册分文件（整表 sha 进 row_segment 指纹，合一张表会让别册过期）：847 列、带小注 222（11-27 gen，jzcls_v1）
  row_segment:
    alt_cuts: corpus/maijing_yolo_alt_cells_2.jsonl   # 11-29 换 CV2 第二版（cv #2154 小注 a/b 配对、#2163 去列尾碎块；sha a0f8d05a）
  # 11-29 CV2：p22 小注左竖被抹，开 inner_bar_span
  column_band:
    inner_bar_span: true
  # 11-29 CV4 #2165：备选与主切 IoU≥0.9 时继承主切 5-b 候选（修 25:4）
  seed_admit:
    alt_inherit_rare: true
  # 11-29 本书 5a 相似度模型（第1册人审刻例微调 base_v1；CV3 核、用户点头上架，R2 level book）
  glyph_match:
    sim_model: {path: models/glyph_sim_maijing/model.pt, fuse: mean}
# 11-28 MJ：Kanripo SBCK 第 2 册范围缺两个半叶（卷三脾胃部「肺氣亭」后＝p18 末–p19 前 8 列；肺大腸部「其脉應」后＝p24 后半–p25 前 4 列）。
# align_ref 只认 references[0]（按页换参校本还没做），故本册改用补文本 corpus/maijing_kanripo_sbck_2.txt（按维基文库补正文，小注仍缺）。
# 判停：p18/19 无对位 138→80（p19 清零）。只影响本册。
references:
  - {file: maijing_kanripo_sbck_2.txt, quality: best, label: kanripo, line_is_column: false, accuracy: mid, form: text, script: faithful}   # 合成本（CV0 11-28：标 mid，段的档不能高于它；cv #1979）
  - {file: maijing_wikisource.txt, quality: low, label: wiki, line_is_column: false, form: text, accuracy: low}
# 职名列（朝散大夫…林億等類次）按列走职名分支，同第 1 册 p11/p37
page_kinds:
  roster_cols:
    5: [2]
    35: [2]
# 维基补文的页（CV0 11-28 要留痕）；缺文处小注两个参校本都没有，按列标无参照（cv #2018，0.9.15 起）
reference_profile:
  segments:
    - {pages: [18, 19, 24, 25], kind: text, accuracy: low, note: "维基补文：Kanripo 缺半叶，p18 末–p19 前 8 列、p24 后半–p25 前 4 列按维基文库补正文，小注无"}
    - {pages: [18], kind: none, cols: ["8-11"], note: "缺文小注"}
    - {pages: [24], kind: none, cols: ["2-5"], note: "缺文小注"}
    - {pages: [25], kind: none, cols: [1], note: "缺文小注（第 4 列下半 Kanripo 有，不标）"}
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

- 2026-11-29T07:38:55Z ★ 标为 main

## MJ 说明（11-29）
- 改动：cv 0.9.19；row_segment 备选表换 CV2 第二版（sha a0f8d05a，#2154/#2163）；column_band.inner_bar_span；seed_admit.alt_inherit_rare（#2165）；glyph_match.sim_model 脉经本书模型 fuse mean（CV3 核、用户点头上架）。0.9.18 下 --force 从 cut 整册，再升 0.9.19 从 char_decide --force。
- 结果：待审 588→578；25:4、25:5 小注对位改好；sim A/B 先前纠正约 40 格整列错位静默错放。
- 判停 33 格：p5/p17/p18 同前（看图非切分）；新 p25:4 五格（厭厭聶聶，字对，CV4 预告）；p50:5、p74:10 小注合并切错（CV2 预告变坏列），与 6:2 一起待 manual-cells。
