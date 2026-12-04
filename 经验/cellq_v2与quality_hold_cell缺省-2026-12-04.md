# cellq_v2 开了之后备选列落选（第2册 46:6，2026-12-04）

**现象**：第2册升 cv0.10.32 整册重跑，第46页 `alt_cols=[6]` 丢了，6 列退回主切，7–19 格整列错一格。

**排查**（exp 分支只跑 46 页，main 不动）：关嵌套小注、jiazhu_rows/dense_rows、frame_layers.bottom 都不回；去掉 `cut_gate.cell_quality: cellq_v2` 就回；只去掉 `quality_hold_cell` 仍丢。

**根因**（CV4）：seed_admit 备选遍在出口闸判 hold 时按格号读到主切的 hold，开了 `cell_quality` 又有 `quality_hold_cell>0`，备选切对的同号格被压回待审，过不了 `ALT_ADMIT_MIN_GAIN=2`。修法 cv #2659（草稿）。

**坑**：`quality_hold_cell` 不写不等于关，缺省是 0.9；要关必须显式写 0。所以「只去掉这一项仍丢」。

**处置**：46:6 先钉回备选切法 21 格（`guji seg pin` 从备选起稿，manager≥0.7.93 含 #1819）；等 #2659 合入、发版、升钉重跑核过后再解钉。第1册 p12 也等这个修，期间不按新配置重跑。
