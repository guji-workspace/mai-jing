# cv0.12.16-c8-g1-k2-pin24

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 78 | 0.10.14 | 12-01 13:23 → 12-01 13:23 | 0.0 分 |
| invert_detect | 78 | 0.10.14 | 12-01 13:23 → 12-01 13:24 | 0.6 分 |
| border_detect | 78 | 0.10.33 | 12-05 03:33 → 12-05 03:38 | 16.7 分 |
| border_detect_gate | 78 | 0.10.33 | 12-05 03:38 → 12-05 03:38 | 1.9 分 |
| seal_detect | 78 | 0.10.33 | 12-05 03:39 → 12-05 03:39 | 1.6 分 |
| column_warp | 78 | 0.10.33、0.10.71、0.11.23、0.11.26 | 12-05 03:39 → 12-21 14:11 | 5.1 分 |
| column_band | 78 | 0.10.33、0.10.71、0.11.23、0.11.26、0.12.16 | 12-05 03:40 → 12-23 03:37 | 0.3 分 |
| column_end | 78 | 0.10.33、0.10.71、0.11.23、0.11.26、0.12.16 | 12-05 03:40 → 12-23 03:37 | 0.4 分 |
| column_geometry | 78 | 0.10.33、0.10.71、0.11.23、0.11.26、0.12.11、0.12.16 | 12-05 03:41 → 12-23 03:37 | 0.6 分 |
| row_segment | 78 | 0.10.33、0.10.71、0.11.23、0.11.26、0.12.11、0.12.16 | 12-05 03:41 → 12-23 03:38 | 13.8 分 |
| cell_shrink | 78 | 0.10.33、0.10.71、0.11.23、0.11.26、0.12.11、0.12.16 | 12-05 03:47 → 12-23 03:38 | 5.2 分 |
| cut_gate | 78 | 0.10.33、0.10.71、0.11.23、0.11.26、0.12.11、0.12.16 | 12-05 03:48 → 12-23 03:38 | 4.6 分 |
| glyph_match | 78 | 0.10.33、0.10.71、0.11.23、0.11.26、0.12.11、0.12.16 | 12-05 03:53 → 12-23 03:40 | 39.6 分 |
| glyph_near | 28 | 0.10.71、0.11.23、0.11.26、0.12.11、0.12.16 | 12-12 21:35 → 12-23 03:41 | 1.4 分 |
| glyph_candidate | 78 | 0.10.33、0.10.71、0.11.23、0.11.26、0.12.11、0.12.16 | 12-05 04:07 → 12-23 03:41 | 5.7 分 |
| cell_traits | 28 | 0.10.71、0.11.23、0.11.26、0.12.11、0.12.16 | 12-12 21:36 → 12-23 03:41 | 0.6 分 |
| glyph_analyzer | 28 | 0.10.71、0.11.23、0.11.26、0.12.11、0.12.16 | 12-12 21:36 → 12-23 03:41 | 0.1 分 |
| align_ref | 78 | 0.10.33、0.10.71、0.11.23、0.11.26、0.12.11、0.12.16 | 12-05 04:13 → 12-23 03:42 | 0.1 分 |
| context_decide | 78 | 0.10.33、0.10.71、0.11.23、0.11.26、0.12.11、0.12.16 | 12-05 04:14 → 12-23 03:42 | 0.2 分 |
| cell_state | 78 | 0.11.26、0.12.11、0.12.16 | 12-17 02:43 → 12-23 03:44 | 1.0 分 |
| group_decision | 78 | 0.11.26、0.12.11、0.12.16 | 12-17 02:44 → 12-23 03:44 | 0.0 分 |
| char_decide | 78 | 0.11.26、0.12.11、0.12.16 | 12-17 02:44 → 12-23 03:44 | 23.2 分 |
| decide_gate | 78 | 0.11.26、0.12.11、0.12.16 | 12-17 02:51 → 12-23 03:44 | 0.1 分 |

## 基本信息

- 册：2
- 存包：2026-12-23T11:58:49Z；说明：MJ 12-23：pin3235 上用 cv0.12.16 只重算 6、72 页（24 列钉之 2:6:2、2:72:7），已 land --only-pages 落 book-text dev c37f62d7a
- 基线（存包时该册的 main）：`cv0.12.11-c7-g1-k2-pin3235`
- 包：`products/99k3i35yww/2/cv0.12.16-c8-g1-k2-pin24`（1670 个文件，19.9 MB）；取回 `guji products pack fetch 2 --label cv0.12.16-c8-g1-k2-pin24 --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.12.16 | fd95ba054da8 | 8 | — | 1 | — | 99k3i35yww@main:3369268 |

## 册配置（存包时）

```yaml
id: "2"
volume: 2   # 11-27 用户定册号 1 位，第 2 册一开始就用新册名「2」（方案 Doc 册号位数统一）
aliases: ["02"]          # 12-22 CV4：字形库刻例仍是旧册名键 v2:02:…，匹配时认作本册（只影响字形库实例号比对，不进指纹、不读事件；事件 12-13 GUJI-789 已改新名）
cv_version: "0.12.16"   # 12-23 升 0.12.16（MJ：落 24 列钉，只重算钉列所在页，guji land --only-pages；副本已验与 0.12.15 逐格同）； 12-17 升 0.11.26（CV0：读口修复 cf5cc009，刻本链 0 步变）；12-17 升 0.11.25（书层 ref_simplified_veto_chars 万；CV4 修迁移人裁信封后整册从 char_decide 重跑读回 48 条人裁）；12-17 升 0.11.23（manager 0.8.27；Sheldon 网站标 27 格切分错，从 column_warp 局部重算 17 页 10,17,18,28,29,30,32,35,37,42,46,50,59,60,72,73,75，加 4 钉 35:2、46:7、30:11、73:6）；12-13 升 0.10.71（CV2 GUJI-788 书层 column_warp.edge_expand 0.03＋edge_expand_min 0.012，只列出的页从 column_warp 局部重跑，不整册）；12-12 升 0.10.65（edge_pair_follow_ref：照录参校本放整理本字，糓穀等 25 格；manager 0.7.149，从 char_decide 局部重跑相关页）；12-11 晚升 0.10.61（manager 0.7.142，从 char_decide 起重标，最终版）；12-11 升 0.10.60（manager 0.7.138，从 char_decide 起重标待审原因，不整册重跑）； 12-06 升 0.10.35（配 manager 0.7.105，钉 b38；不重跑）；12-05 升 0.10.33（#2664 manual-cells 认 jiazhu_solo、#2659；配 manager 0.7.98）；12-03 升 0.10.27（含 D：uid 步内查账修复；col_kind／jiazhu_net 缺省开经 CV2 A/B 钉列 0 变坏）；12-02 升 0.10.23（manager ≥0.7.85；指纹同 0.10.19；加 seed_admit.ref_error_table 榖→穀）；12-02 升 0.10.19（#2497 无字人裁也按 u 绑）；12-02 升 0.10.18 12-02 升 0.10.18（#2482 seed_admit.ref_simplified_lib 补 数蛰禄 6 格、#2493 iron_cp_tie 缺省开；底库仍 b37）；12-02 升 0.10.17 12-02 升 0.10.17（#2483 human_by_u 只认人裁、skip 盖旧条；跳过 0.10.16 的误绑）；12-02 升 0.10.16（12-02 升 0.10.16（底库 b37、human_by_u/human_u_prefer 缺省开照用、#2474 备选表平移、#2475 数蛰盖禄、钉子判过期补全）；12-01 升 0.10.14（12-01 升 0.10.14（#2454 border_detect.top_snap_bar；A/B 见 2.yaml frame_layers 注）；12-01 升 0.10.13（#2442 gd_alt_ids_guard 缺省开）；12-01 升 0.10.11（col_slots #2306/#2320/#2378/#2383、#2411 ink_blob_empty 修夹注）；11-30 升 0.10.5（#2251 备选表护栏、#2252 stroke_guard）；11-30 升 0.10.2（含 #2207 manual_ink_fit_foreign、#2217 jiazhu_pair_check、#2201 备选列识字）；11-29 升 0.9.20（日本新字体 mid 档不照录）；0.9.19（#2169 照录异体、#2175 拦新字体）；0.9.18（sim 模型表行 #2166、alt_inherit_rare #2165）； 11-28 升 0.9.16（列级无参照 #2018、char_decide 改名）；11-27 开跑用 0.9.10＋底库 b35
glyph_pin: 1   # 12-04 出 v0.1 前钉字形库快照 g1（对应包 g-1ccd86）
corpus: 8   # 12-23 n8＝底库 b43（MJ，随 cv0.12.16 落 24 列钉）；12-17 n7＝底库 b42（4a 线程出，cv0.11.23 文件一致）；12-11 晚 n6＝底库 b40（cv 0.10.61 待审原因最终版重标）；12-11 钉子账 n5＝底库 b39（cv 0.10.60 重标待审原因，GM2 GUJI-788）； 12-02 钉子账 n3＝底库 b37＋书库 v2（cv 0.10.16 要 b37）；11-28 书库 v2（加第2册补文本 maijing_kanripo_sbck_2.txt；CV0 定，第1册仍钉 1）
page_switches: maijing_page_switches.jsonl   # 12-22 CV2 脉经 19 格四开关按页开（cv be7c6d2b，≥0.12.11 才认；表在 ai-team domain/CV/A22/MJ-19格-1221/）
title: "脈經 第2冊"
raw_dir: data_full/02
raw_pattern: "{page}.png"
dev_set: [20, 21, 40, 41]
# 不少页无界行，竖线走网格；列距实测 192（12 列框宽约 2300，2026-11-17 全书量）
column_grid: true
# 12-01 cv0.10.14 #2454（CV1）：脈經上框单线。配 border_detect.top_snap_bar，上框贴回框条（原 16 页把字顶横墨当上框、判 double、截列首 47–60px）。
# A/B（只钉 0.10.14 对 加这两项，全册版面＋切字）：上框改动 20 页（CV1 16 页＋23、24、50、74），cut-2d free 45→46/49（51:4 翻对，0 变坏）；
# 51:4–7、49:5 列首不再截；p24 右上角墨污让竖线跑偏、小注两列丢双行，用 hline_hints 24 顶 735 压住（竖线与只钉版逐位同）。
frame_layers: {top: 1, bottom: 1}   # 12-04 随 0.10.32 升钉（CV0 清单）
col_pitch: 192

# 11-27 第2册 10 页小样（实正文 7 页）：vline_track 开 送审 125、关 94；p24（双行小注密集页）开时 1、2 列整列列线错位成乱码，关后读对。同 01 册关掉。
params:
  border_detect:
    vline_track: false
    top_snap_bar: true   # 12-01 cv #2454，见顶上 frame_layers 注
    hline_hints: {24: {top: 735}}   # 12-01：p24 开 top_snap_bar 后竖线被右上墨污带偏，人给上框
  # YOLO 整列备选格表按册分文件（整表 sha 进 row_segment 指纹，合一张表会让别册过期）：847 列、带小注 222（11-27 gen，jzcls_v1）
  row_segment:
    alt_cuts: corpus/maijing_yolo_alt_cells_2_v43.jsonl   # 12-01 v4.3＝v4.2 在上框改动 20 页（6 9 13 14 16 21 23 24 31 32 37 46 48 49 50 51 58 60 74 75）按 cv0.10.14 新列高平移 y、改 col_h（239 行；旧表 col_h 差 >4px 整列备选失效，待审 342→389）；11-30 换 CV2 v4.2（sha 15d6ddae＝v4.1 a694882f 去 14:7、23:6、23:10、24:3 版框顶格、删 10:6 行走主切，再修 21:9 小注）；v4 18e0a52f、第二版 a0f8d05a 备份 run/bak
    col_slots: corpus/maijing_col_slots_2.jsonl   # 12-01 CV2 逐列字数表 v1（16 列，首跑包出表；Q2）
    boundary_net: boundary_net_shiji_v1   # 12-03 字间判官（CV2 逐列看 19 列：14 旧金标偏、2 真变坏、3 看不准，总管口径开）
    boundary_net_p: 0.05
    jiazhu_rows: true   # 12-04 0.10.32 升钉清单（CV0 12-03/04 定）
    jiazhu_dense_rows: true   # cv #2582
    nested_pair_gate: 0.5   # cv #2601 嵌套小注并格，脉经开（CV0/CV2 定）
    nested_note_split: true
    jiazhu_pair_check: true   # 11-30 cv #2217（0.10.1）：雙行小注段里左右结构大字按整格切；整册主切改对 6 列、0 误判（CV2）
  # 11-29 CV2：p22 小注左竖被抹，开 inner_bar_span
  column_end:
    e_fringe_max: null   # 12-04 0.10.32 #2599 缺省 4，写回旧值 null
  column_band:
    inner_bar_span: true
    # 11-30 CV2 #2252（v0.10.5）：无界行页贴边档别把字竖当界行抹，A/B 抹笔报警 14→5、待审不变
    stroke_guard: 0.35
  # 11-29 CV4 #2165：备选与主切 IoU≥0.9 时继承主切 5-b 候选（修 25:4）
  seed_admit:
    alt_inherit_rare: true
    ref_simplified_lib: true   # 12-02 cv #2482（0.10.18）：整理本字在 simplified_refs.txt 且库首位是其正字时取库字（数蛰禄 6 格 9:1:5b 6:9:9a 23:2:18b 28:11:16b 28:12:1b 35:2:7）
    read_3c: true   # 11-30 cv #2201（0.10.1）备选列识字：11-29 整册三臂 A/B 559→546、新放行 31 格看图全对 0 错放（A2 臂）
  align_ref:
    read_3c: true   # 同上 #2201
    alt_text_count_slack: 2   # 11-29 CV4：10:9 备选被门槛挡，1→2（37 页 A/B 新放行 4 格全对、0 错放）；只写本册，不改 book_defaults（第1册已出 v0.1）
    # replace_form: lib 11-29 移到 book_defaults（第2册 A/B 58 格翻转、看图基本都对）
  # 11-29 本书 5a 相似度模型（第1册人审刻例微调 base_v1；CV3 核、用户点头上架，R2 level book）
  context_decide:
    alt_columns: true   # 同 book_defaults（册层写 context_decide 会整段盖掉书层，故重写一遍）
    read_3c: true   # 同上 #2201
  glyph_candidate:
    enabled: true
    alt_columns: true   # 同上 #2201（A2 臂）
  # 11-30 cv #2207（0.10.1）：人钉列框内邻字残笔抹白，修钉子列相邻框互压（12 页 A/B 待审 92→90、无变坏）
  cell_shrink:
    side_rule_trim: null   # 同上，#2562 缺省开，旧值关
    end_rule_trim: null   # 同上，#2544 缺省开，旧值关
    manual_ink_fit: true
    manual_ink_fit_foreign: true
  # glyph_match 12-06 CV0 收到书层（sim_model 同值）、旧值删掉，见 book_defaults
  # 12-01 CV0/CV2：col_slots 套表时别把邻列字挡下（册层）
  cut_gate:
    foreign_hold_nb: 0
    cell_quality: cellq_v2   # 12-04 0.10.32 升钉清单（不写 hold_col_flags）
    seam_mask: true
    quality_hold_cell: 0.9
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

- 2026-12-23T11:59:09Z ★ 标为 main
