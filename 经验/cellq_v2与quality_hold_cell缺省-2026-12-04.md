# cellq_v2 开了之后备选列落选（第2册 46:6，2026-12-04）

**现象**：第2册升 cv0.10.32 整册重跑，第46页 `alt_cols=[6]` 丢了，6 列退回主切，7–19 格整列错一格。

**排查**（exp 分支只跑 46 页，main 不动）：关嵌套小注、jiazhu_rows/dense_rows、frame_layers.bottom 都不回；去掉 `cut_gate.cell_quality: cellq_v2` 就回；只去掉 `quality_hold_cell` 仍丢。

**根因**（CV4）：seed_admit 备选遍在出口闸判 hold 时按格号读到主切的 hold，开了 `cell_quality` 又有 `quality_hold_cell>0`，备选切对的同号格被压回待审，过不了 `ALT_ADMIT_MIN_GAIN=2`。修法 cv #2659（草稿）。

**坑**：`quality_hold_cell` 不写不等于关，缺省是 0.9，所以「只去掉这一项仍丢」。**不要靠显式写 0 去关它**：0 会关掉整册所有主切格的质量 hold、改指纹，还会盖住真正切坏的框；第2册书层保持 0.9，册层 `foreign_hold_nb: 0` 是另一个开关，也不动。

**处置**：46:6 先钉回备选切法 21 格（`guji seg pin` 从备选起稿，manager≥0.7.93 含 #1819）；等 #2659 合入、发版、升钉重跑核过后再解钉。第1册 p12 也等这个修，期间不按新配置重跑。

**待办（#2659 随下一版 cv 发出后）**：本机先撤 46:6 的钉（备份 run/manual-cells.pre_46_6.jsonl），只重跑第 5、20、46 页；看 seed_admit 日志第 6 列备选待审数，alt_cols 要含 46:6、5:11、20:5，46:6 是 21 格、字和 u 同 pins10；通过再整册 --force 重跑，预期放行字只有榖→穀 3 格变；推库先报总管排时段。
