# cv0.12.16-c7-g3-k2-pin39

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 54 | 0.10.35 | 12-06 15:39 → 12-06 15:39 | 0.0 分 |
| invert_detect | 54 | 0.10.35 | 12-06 15:39 → 12-06 15:39 | 0.4 分 |
| border_detect | 54 | 0.10.35 | 12-06 15:39 → 12-06 15:42 | 9.2 分 |
| border_detect_gate | 54 | 0.10.35 | 12-06 15:42 → 12-06 15:42 | 1.3 分 |
| seal_detect | 54 | 0.10.36 | 12-06 18:56 → 12-06 18:56 | 0.9 分 |
| column_warp | 54 | 0.10.36、0.10.71 | 12-06 18:56 → 12-12 21:59 | 2.1 分 |
| column_band | 54 | 0.10.36、0.12.16 | 12-06 18:57 → 12-23 05:21 | 1.6 分 |
| column_end | 54 | 0.10.36、0.12.16 | 12-06 18:57 → 12-23 05:21 | 0.3 分 |
| column_geometry | 54 | 0.10.36、0.12.16 | 12-06 18:57 → 12-23 05:21 | 0.1 分 |
| row_segment | 54 | 0.10.36、0.12.16 | 12-06 18:59 → 12-23 05:22 | 27.9 分 |
| cell_shrink | 54 | 0.10.36、0.12.16 | 12-06 19:11 → 12-23 05:22 | 2.2 分 |
| cut_gate | 54 | 0.10.36、0.12.16 | 12-06 19:12 → 12-23 05:22 | 2.4 分 |
| glyph_match | 54 | 0.10.36、0.12.16 | 12-06 19:19 → 12-23 05:23 | 31.5 分 |
| glyph_near | 54 | 0.10.36、0.12.16 | 12-06 19:25 → 12-23 05:24 | 1.2 分 |
| glyph_candidate | 54 | 0.10.36、0.12.16 | 12-06 19:25 → 12-23 05:24 | 2.9 分 |
| cell_traits | 7 | 0.12.16 | 12-23 04:56 → 12-23 05:24 | 0.2 分 |
| glyph_analyzer | 54 | 0.10.36、0.12.16 | 12-06 19:28 → 12-23 05:24 | 0.1 分 |
| align_ref | 54 | 0.10.36、0.12.16 | 12-06 19:28 → 12-23 05:24 | 0.1 分 |
| context_decide | 54 | 0.10.36、0.12.16 | 12-06 19:29 → 12-23 05:24 | 0.1 分 |
| cell_state | 54 | 0.10.61、0.10.65、0.12.16 | 12-11 05:04 → 12-23 05:26 | 0.8 分 |
| group_decision | 54 | 0.10.61、0.10.65、0.12.16 | 12-11 05:05 → 12-23 05:26 | 0.0 分 |
| char_decide | 54 | 0.10.61、0.10.65、0.12.16 | 12-11 05:05 → 12-23 05:26 | 3.8 分 |
| decide_gate | 54 | 0.10.61、0.10.65、0.12.16 | 12-11 05:06 → 12-23 05:26 | 0.1 分 |

## 基本信息

- 册：6
- 存包：2026-12-24T01:39:30Z；说明：MJ 12-24：ee788 上用 cv0.12.16＋b43 只重算钉列页 13,22,25,26,37,39,51，land --only-pages 落 book-text dev 5f1a8462f；GM2 页单＋用户准
- 基线（存包时该册的 main）：`cv0.10.71-c5-g3-k2-ee788`
- 包：`products/99k3i35yww/6/cv0.12.16-c7-g3-k2-pin39`（1221 个文件，11.1 MB）；取回 `guji products pack fetch 6 --label cv0.12.16-c7-g3-k2-pin39 --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.12.16 | fd95ba054da8 | 7 | — | 3 | — | 99k3i35yww@main:3430088 |

## 册配置（存包时）

```yaml
id: "6"
volume: 6   # 12-06 册号一位（用户 11-27 定）；旧名 06.yaml 留着（旧 11-18 人裁在 06 名下，照第2册先例不写 aliases，另按 migrate-plan 配 u）
aliases: ["06"]          # 12-22 CV4：字形库刻例仍是旧册名键 v2:06:…，匹配时认作本册（只影响字形库实例号比对，不进指纹、不读事件；事件 12-13 GUJI-789 已改新名）
cv_version: "0.12.16"   # 12-23 升 0.12.16（MJ：落钉列，只重算钉列页，land --only-pages）； 12-13 升 0.10.71（CV2 GUJI-788 书层 column_warp.edge_expand 0.03＋edge_expand_min 0.012，只列出的页从 column_warp 局部重跑，不整册）；12-12 升 0.10.65（edge_pair_follow_ref：照录参校本放整理本字，糓穀等 25 格；manager 0.7.149，从 char_decide 局部重跑相关页）；12-11 晚升 0.10.61（manager 0.7.142，从 char_decide 起重标，最终版）；12-11 升 0.10.60（manager 0.7.138，从 char_decide 起重标待审原因，不整册重跑）； 12-07 升 0.10.36（seal_detect.stain_fit 缺省改回 false，从 seal_detect 重跑；manager 0.7.106、底库 b38 不变）；12-06 首跑 0.10.35
corpus: 7   # 12-23 n7＝底库 b43（MJ，随 cv0.12.16 落钉列）；12-17 n6＝底库 b42（cv0.11.23，修 confusable_human／pairkind 漂移）；12-11 晚 n5＝底库 b40（cv 0.10.61 待审原因最终版重标）；12-11 钉子账 n4＝底库 b39（cv 0.10.60 重标待审原因，GM2 GUJI-788）； 钉子账 corpus-pack/pins/6.json：n2＝旧口径书库 v2（迁移首行），n3＝底库 b38＋书库 v2
glyph_pin: 3   # 12-09 CV3 g3（glyph-f90792c9，g2＋第二轮 36 格、勅改勑）；g2（glyph-a207e101，补 p47/51/52 刻手 147 例）；只重判 p47/51/52；g1＝借全唐文 human+auto＋本书刻例
title: "脈經 第6冊"
raw_dir: data_full/06
raw_pattern: "{page}.png"
dev_set: [20, 21, 40, 41]
# 不少页无界行，竖线走网格；列距实测 192（12 列框宽约 2300，2026-11-17 全书量）
column_grid: true
col_pitch: 192
frame_layers: {top: 1, bottom: 1}   # 同第2册（0.10.32 升钉清单）
# 缺页（2026-11-18 核实；用户定只按图片页号记）
gaps:
  - after_page: 20
    what: 卷九叶九、叶十
    kind: 原书缺
    est_chars: 830
    evidence: 图 20 版心叶八、图 21 版心叶十一，同一对开相邻；参校本断档约 830 字（claude 2026-11-18）
# 职名列（卷九、卷十卷首；刊记／牒文官衔列）；p47 刊记、p49 题记、p51–52 国子监牒文两个参校本都没有（12-07 首跑核：Kanripo/维基均无『紹聖』『國子監』），按无参照页处理
page_kinds:
  roster_cols:
    5: [2]
    33: [2]   # 卷十卷首职名列（12-07 alt-roster 包 seg check 6:33:2 需钉子）
    47: [4, 5, 6]   # 熙寧刊记官衔列（大小字混排），12-07 本机试走职名分支 1× 看图格对
    52: [5, 6, 7, 8, 9, 10, 11, 12]   # 紹聖牒文后官衔列，同上
  no_ref: [47, 49, 51, 52]
reference_profile:
  segments:
    - {pages: [47, 49, 51, 52], kind: none, note: "刊记、题记与国子监牒文，参校本无此段"}
# 以下册层参数照第2册通用项（第2册 A/B 过的开关；本册专属的备选表、钉子、参校本补文另加）
params:
  border_detect:
    vline_track: false   # 第1、2册小样都是关好（双行小注页开时整列错位）
    top_snap_bar: true   # cv #2454：脈經上框单线
  row_segment:
    alt_cuts: corpus/maijing_yolo_alt_cells_6.jsonl   # 12-07 MJ 按首跑包 first-v01035 出本册 YOLO 整列备选格表（502 列、带小注 28；jzcls_v1）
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

- 2026-12-24T01:39:39Z ★ 标为 main
