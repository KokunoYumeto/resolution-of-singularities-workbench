"""How well the build's parts fit the chapters they hold (series session e2b8ab5c, Claude Opus 5.5 at effort max, 11 Dec 2026).
usage: python -I -B part_drift.py <out_dir> [<out_dir> ...]
The build cuts the dependency-sorted chapter sequence into parts at fixed anchor chapters (build_v1.PART_ANCHORS_C6). When a
checkpoint changes the dependencies, an anchor can sort late and the chapters of its theme land in the part before it. This
prints, for each build, every chapter's theme (its part in C6's own order, old_pos, cut at the same anchors) against the part
the build gave it, and the best cut of the same sequence into the parts in the same order (most chapters in their theme's part)."""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from build_v1 import PART_ANCHORS_C6  # noqa: E402

anchor_title = dict(PART_ANCHORS_C6)


def themes(rows):
    """theme of each unit: walk C6's own order (old_pos); an anchor opens its part"""
    th, cur = {}, None
    for r in sorted(rows, key=lambda r: int(r["old_pos"])):
        if r["unit"] in anchor_title:
            cur = anchor_title[r["unit"]]
        th[r["unit"]] = cur or PART_ANCHORS_C6[0][1]
    return th


def best_cut(seq, order):
    """seq: themes along the edition's order; order: the part titles in edition order. Contiguous parts in that order, each
    non-empty; maximise the chapters whose part is their theme. Returns (score, boundaries)."""
    n, k = len(seq), len(order)
    NEG = -10 ** 9
    dp = [[NEG] * (n + 1) for _ in range(k + 1)]
    back = [[0] * (n + 1) for _ in range(k + 1)]
    dp[0][0] = 0
    pref = {t: [0] * (n + 1) for t in order}
    for t in order:
        for i, s in enumerate(seq):
            pref[t][i + 1] = pref[t][i] + (s == t)
    for j in range(1, k + 1):
        t = order[j - 1]
        for e in range(j, n + 1):
            best, arg = NEG, 0
            for s0 in range(j - 1, e):
                if dp[j - 1][s0] == NEG:
                    continue
                v = dp[j - 1][s0] + pref[t][e] - pref[t][s0]
                if v > best:
                    best, arg = v, s0
            dp[j][e], back[j][e] = best, arg
    cuts, e = [], n
    for j in range(k, 0, -1):
        s0 = back[j][e]
        cuts.append((order[j - 1], s0 + 1, e))
        e = s0
    return dp[k][n], cuts[::-1]


for out in sys.argv[1:]:
    rows = list(csv.DictReader(open(Path(out) / "ORDER.tsv", encoding="utf-8"), delimiter="\t"))
    rows.sort(key=lambda r: int(r["new_pos"]))
    th = themes(rows)
    seq = [th[r["unit"]] for r in rows]
    built = [r["part_title"] for r in rows]
    agree = sum(a == b for a, b in zip(seq, built))
    print("==", out)
    print("chapters in their theme's part, as built: %d of %d" % (agree, len(rows)))
    order_built = []
    for b in built:
        if b not in order_built:
            order_built.append(b)
    canon = []
    for s in seq:  # the themes in the order of their median chapter
        pass
    pos = {}
    for i, s in enumerate(seq):
        pos.setdefault(s, []).append(i)
    canon = sorted(pos, key=lambda t: sorted(pos[t])[len(pos[t]) // 2])
    for name, order in (("parts in the build's order", order_built), ("parts in the order of their themes' median chapter", canon)):
        sc, cuts = best_cut(seq, order)
        print("best cut, %s: %d of %d" % (name, sc, len(rows)))
        for t, a, b in cuts:
            print("   %3d-%3d  %-75s  %d of %d in theme" % (a, b, t[:75], sum(1 for i in range(a - 1, b) if seq[i] == t), b - a + 1))
    # runs of the theme sequence, compressed
    runs, prev = [], None
    for i, s in enumerate(seq, 1):
        if s != prev:
            runs.append([s, i, i])
            prev = s
        else:
            runs[-1][2] = i
    print("theme runs along the edition (%d runs):" % len(runs))
    print("   " + " | ".join("%d-%d %s" % (a, b, s.split()[0][:10]) for s, a, b in runs))
