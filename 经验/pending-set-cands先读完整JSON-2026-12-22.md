# pending set --field cands= 会把空值写进去（2026-12-22）
- 坑：`guji pending show <册> <id> --json` 输出在 JSON 后面还带「## 改动记录」文本，用 json.loads 读整段会报 Extra data。脚本报错后输出是空的，`pending set --field cands=` 拿空串照样写进去，结果把卡的候选清空了。
- 这次清空了 4 张卡（3 册膂 4 格），用网站 /api/pending 读回的旧 cands 恢复后，重新 db sync。
- 做法：读 show 输出用 `json.JSONDecoder().raw_decode`；写之前先 `test -s` 确认文件非空；更稳的是直接从网站 /api/pending 拿 cands 来改。
