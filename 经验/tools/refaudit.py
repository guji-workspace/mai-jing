"""参校本覆盖审计：本书定字文本 vs Kanripo 参校本，用 n-gram 锚点找
(1) 参校本里没被本书任何文字对上的长段（＝被舍弃的参校文字）
(2) 本书里对不上参校本的长段（＝无参校的格）
用法: python3 refaudit.py <prod_root> <corpus.txt> [K] [MINRUN]
"""
import json, sys, re, glob, os
from collections import defaultdict

root, corpus = sys.argv[1], sys.argv[2]
K = int(sys.argv[3]) if len(sys.argv) > 3 else 4
MINRUN = int(sys.argv[4]) if len(sys.argv) > 4 else 12

HAN = re.compile(r'[\u3400-\u9fff\U00020000-\U0003ffff\uf900-\ufaff]')

def book_chars():
    out = []  # (char, cell_id)
    for vol in sorted(os.listdir(root)):
        step = 'char_decide' if os.path.isdir(f'{root}/{vol}/char_decide') else 'seed_admit'
        for f in sorted(glob.glob(f'{root}/{vol}/{step}/p*.json')):
            d = json.load(open(f))
            d = d.get(step) or next(iter(d.values()))
            for col in d.get('columns') or []:
                chars = col.get('chars') or []
                bys = defaultdict(list)
                for ch in chars:
                    bys[ch.get('slot', 0)].append(ch)
                run = []
                def flush():
                    for sub in ('a', 'b'):
                        for c in run:
                            if c.get('sub') == sub:
                                out.append((c.get('char') or '', c['id']))
                    run.clear()
                for s in sorted(bys):
                    cs = bys[s]
                    if any(c.get('sub') for c in cs):
                        run.extend(cs)
                    else:
                        flush()
                        for c in cs:
                            out.append((c.get('char') or '', c['id']))
                flush()
    return [(c, i) for c, i in out if c and HAN.match(c)]

def ref_chars():
    out = []  # (char, line_no)
    for ln, line in enumerate(open(corpus, encoding='utf-8'), 1):
        if line.startswith('#'):
            continue
        for c in line:
            if HAN.match(c):
                out.append((c, ln))
    return out

# 异体归一（粗）：脉脈、并几个常见对，避免假缺口
NORM = str.maketrans({'脈': '脉', '爲': '為', '于': '於', '岀': '出', '遟': '遲', '数': '數', '変': '變',
                      '隂': '陰', '㣲': '微', '兊': '兌'})
def n(s):
    return s.translate(NORM)

B = book_chars(); R = ref_chars()
bs = n(''.join(c for c, _ in B)); rs = n(''.join(c for c, _ in R))
idx = defaultdict(list)
for i in range(len(rs) - K + 1):
    idx[rs[i:i + K]].append(i)
bcov = [False] * len(bs); rcov = [False] * len(rs)
# 单调锚：只取在参校本里唯一的 gram，再按位置单调性筛（LIS 太重，用窗口：与上一锚距离不超过 3000）
anchors = []
for i in range(len(bs) - K + 1):
    p = idx.get(bs[i:i + K])
    if p and len(p) == 1:
        anchors.append((i, p[0]))
# 去离群：要求相邻锚的 ref 位置大致递增
good = []
for j, (i, p) in enumerate(anchors):
    nb = [q for _, q in anchors[max(0, j - 5):j + 6]]
    nb.sort()
    med = nb[len(nb) // 2]
    if abs(p - med) < 400:
        good.append((i, p))
for i, p in good:
    for k in range(K):
        bcov[i + k] = True; rcov[p + k] = True
# 再用非唯一 gram 在锚附近补（±200）
import bisect
gb = [i for i, _ in good]
for i in range(len(bs) - K + 1):
    if all(bcov[i:i + K]):
        continue
    p = idx.get(bs[i:i + K])
    if not p:
        continue
    j = bisect.bisect_left(gb, i)
    near = [good[x][1] + (i - good[x][0]) for x in (j - 1, j) if 0 <= x < len(good)]
    for q in p:
        if any(abs(q - e) < 200 for e in near):
            for k in range(K):
                bcov[i + k] = True; rcov[q + k] = True
            break

def runs(cov, minrun):
    res = []; s = None
    for i, c in enumerate(cov + [True]):
        if not c and s is None:
            s = i
        elif c and s is not None:
            if i - s >= minrun:
                res.append((s, i))
            s = None
    return res

print(f'本书 {len(bs)} 字，参校本 {len(rs)} 字；锚 {len(good)}；本书覆盖 {sum(bcov)/len(bs):.3f}，参校覆盖 {sum(rcov)/len(rs):.3f}')
print(f'\n== 参校本未被对上的长段（≥{MINRUN} 字）==')
rr = runs(rcov, MINRUN)
for s, e in rr:
    # 前后本书锚定位
    before = [i for i, p in good if p < s]
    after = [i for i, p in good if p >= e]
    bpos = B[before[-1]][1] if before else '-'
    apos = B[after[0]][1] if after else '-'
    print(f'参校行{R[s][1]}  {e-s}字  本书在 {bpos} 与 {apos} 之间：{"".join(c for c,_ in R[s:e])[:80]}')
print(f'\n== 本书对不上参校本的长段（≥{MINRUN} 字）==')
for s, e in runs(bcov, MINRUN):
    print(f'{B[s][1]} → {B[e-1][1]}  {e-s}字：{"".join(c for c,_ in B[s:e])[:60]}')
