# cv0.12.16-c7-g1-k2-pin29dry

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 60 | 0.10.35 | 12-06 15:39 → 12-06 15:39 | 0.0 分 |
| invert_detect | 60 | 0.10.35 | 12-06 15:39 → 12-06 15:39 | 0.5 分 |
| border_detect | 60 | 0.10.35 | 12-06 15:40 → 12-06 15:42 | 10.2 分 |
| border_detect_gate | 60 | 0.10.35 | 12-06 15:42 → 12-06 15:43 | 1.3 分 |
| seal_detect | 60 | 0.10.36 | 12-06 18:56 → 12-06 18:57 | 0.8 分 |
| column_warp | 60 | 0.10.36、0.10.71 | 12-06 18:57 → 12-12 21:53 | 2.3 分 |
| column_band | 60 | 0.10.36、0.10.71、0.12.16 | 12-06 18:57 → 12-23 04:40 | 0.2 分 |
| column_end | 60 | 0.10.36、0.10.71、0.12.16 | 12-06 18:57 → 12-23 04:40 | 0.3 分 |
| column_geometry | 60 | 0.10.36、0.10.71、0.12.16 | 12-06 18:58 → 12-23 04:40 | 0.1 分 |
| row_segment | 60 | 0.10.36、0.10.71、0.12.16 | 12-06 18:58 → 12-23 04:41 | 35.4 分 |
| cell_shrink | 60 | 0.10.36、0.10.71、0.12.16 | 12-06 19:16 → 12-23 04:41 | 2.5 分 |
| cut_gate | 60 | 0.10.36、0.10.71、0.12.16 | 12-06 19:17 → 12-23 04:41 | 2.7 分 |
| glyph_match | 60 | 0.10.36、0.10.71、0.12.16 | 12-06 19:20 → 12-23 04:43 | 39.4 分 |
| glyph_near | 60 | 0.10.36、0.10.71、0.12.16 | 12-06 19:31 → 12-23 04:43 | 0.9 分 |
| glyph_candidate | 60 | 0.10.36、0.10.71、0.12.16 | 12-06 19:31 → 12-23 04:43 | 3.4 分 |
| cell_traits | 9 | 0.10.71、0.12.16 | 12-12 21:57 → 12-23 04:44 | 0.2 分 |
| glyph_analyzer | 60 | 0.10.36、0.10.71、0.12.16 | 12-06 19:34 → 12-23 04:44 | 0.1 分 |
| align_ref | 60 | 0.10.36、0.10.71、0.12.16 | 12-06 19:35 → 12-23 04:44 | 0.1 分 |
| context_decide | 60 | 0.10.36、0.10.71、0.12.16 | 12-06 19:35 → 12-23 04:44 | 0.2 分 |
| cell_state | 60 | 0.10.61、0.10.65、0.10.71、0.12.16 | 12-11 05:01 → 12-23 04:46 | 0.8 分 |
| group_decision | 60 | 0.10.61、0.10.65、0.10.71、0.12.16 | 12-11 05:02 → 12-23 04:46 | 0.0 分 |
| char_decide | 60 | 0.10.61、0.10.65、0.10.71、0.12.16 | 12-11 05:03 → 12-23 04:46 | 4.3 分 |
| decide_gate | 60 | 0.10.61、0.10.65、0.10.71、0.12.16 | 12-11 05:03 → 12-23 04:46 | 0.0 分 |

## 基本信息

- 册：5
- 存包：2026-12-24T05:25:09Z；说明：MJ 12-24 只供干跑，不标 main
- 基线（存包时该册的 main）：`cv0.10.71-c5-g1-k2-ee788`
- 包：`products/99k3i35yww/5/cv0.12.16-c7-g1-k2-pin29dry`（1354 个文件，14.4 MB）；取回 `guji products pack fetch 5 --label cv0.12.16-c7-g1-k2-pin29dry --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.12.16 | fd95ba054da8 | 7 | — | 1 | — | 99k3i35yww@main:3454762 |

## 册配置（存包时）

```yaml
id: "5"
volume: 5   # 12-06 册号一位（用户 11-27 定）；旧名 05.yaml 留着（旧 11-18 人裁在 05 名下，照第2册先例不写 aliases，另按 migrate-plan 配 u）
aliases: ["05"]          # 12-22 CV4：字形库刻例仍是旧册名键 v2:05:…，匹配时认作本册（只影响字形库实例号比对，不进指纹、不读事件；事件 12-13 GUJI-789 已改新名）
cv_version: "0.12.16"   # 12-23 升 0.12.16（MJ：落钉列，只重算钉列页，land --only-pages）； 12-13 升 0.10.71（CV2 GUJI-788 书层 column_warp.edge_expand 0.03＋edge_expand_min 0.012，只列出的页从 column_warp 局部重跑，不整册）；12-12 升 0.10.65（edge_pair_follow_ref：照录参校本放整理本字，糓穀等 25 格；manager 0.7.149，从 char_decide 局部重跑相关页）；12-11 晚升 0.10.61（manager 0.7.142，从 char_decide 起重标，最终版）；12-11 升 0.10.60（manager 0.7.138，从 char_decide 起重标待审原因，不整册重跑）； 12-07 升 0.10.36（seal_detect.stain_fit 缺省改回 false，从 seal_detect 重跑；manager 0.7.106、底库 b38 不变）；12-06 首跑 0.10.35
corpus: 7   # 12-23 n7＝底库 b43（MJ，随 cv0.12.16 落钉列）；12-17 n6＝底库 b42（cv0.11.23，修 confusable_human／pairkind 漂移）；12-11 晚 n5＝底库 b40（cv 0.10.61 待审原因最终版重标）；12-11 钉子账 n4＝底库 b39（cv 0.10.60 重标待审原因，GM2 GUJI-788）； 钉子账 corpus-pack/pins/5.json：n2＝旧口径书库 v2（迁移首行），n3＝底库 b38＋书库 v2
glyph_pin: 1   # 字形库快照 g1（借全唐文 human+auto＋本书刻例）
title: "脈經 第5冊"
raw_dir: data_full/05
raw_pattern: "{page}.png"
dev_set: [20, 21, 40, 41]
# 不少页无界行，竖线走网格；列距实测 192（12 列框宽约 2300，2026-11-17 全书量）
column_grid: true
col_pitch: 192
frame_layers: {top: 1, bottom: 1}   # 同第2册（0.10.32 升钉清单）
# 职名列（朝散大夫…林億等類次，卷八卷首）按列走职名分支，同第1、2册
page_kinds:
  roster_cols:
    5: [2]
# 以下册层参数照第2册通用项（第2册 A/B 过的开关；本册专属的备选表、钉子、参校本补文另加）
params:
  border_detect:
    vline_track: false   # 第1、2册小样都是关好（双行小注页开时整列错位）
    top_snap_bar: true   # cv #2454：脈經上框单线
  row_segment:
    alt_cuts: corpus/maijing_yolo_alt_cells_5.jsonl   # 12-07 MJ 按首跑包 first-v01035 出本册 YOLO 整列备选格表（638 列、带小注 57；jzcls_v1）
    boundary_net: boundary_net_shiji_v1   # 字间判官（第2册 12-03 开）
    boundary_net_p: 0.05
    jiazhu_rows: true
    jiazhu_dense_rows: true   # cv #2582
    nested_pair_gate: 0.5   # cv #2601
    nested_note_split: true
    jiazhu_pair_check: true   # cv #2217
  column_end:
    e_fringe_max: null   # 0.10.32 #2599 缺省 4，同第2册写旧值
  column_band:
    inner_bar_span: true
    stroke_guard: 0.35   # cv #2252
  seed_admit:
    alt_inherit_rare: true   # cv #2165
    ref_simplified_lib: true   # cv #2482
    read_3c: true   # cv #2201 备选列识字
  align_ref:
    read_3c: true
    alt_text_count_slack: 2
  context_decide:
    alt_columns: true
    read_3c: true
  glyph_candidate:
    enabled: true
    alt_columns: true
  cell_shrink:
    side_rule_trim: null   # #2562 缺省开，同第2册关
    end_rule_trim: null   # #2544 缺省开，同第2册关
    manual_ink_fit: true
    manual_ink_fit_foreign: true
  cut_gate:
    foreign_hold_nb: 0
    cell_quality: cellq_v2
    seam_mask: true
    quality_hold_cell: 0.9
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

