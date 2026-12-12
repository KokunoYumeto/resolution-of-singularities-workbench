"""Claude's Track A for the statements Gemini's Track A did not reach (series session e2b8ab5c, Claude Opus 5.5 at effort max,
11-12 Dec 2026; the user: V1 quality, no sub-agents, no waiting for Gemini).

  view <kind> <start> <n>   kind = c6 (statements with human sources the writing run read itself), lead (only batch leads),
                            none (neither); prints the statements of that kind in book order, numbered from <start>.
  compose <decisions.txt> <NN> <kind>
                            turns decision lines into monograph_work/track_a/results/A_<NN>.json in Gemini's schema.

A decision line:  label | origin | relation | refs | detail
  origin    H (human_source), A (ai_origin), B (both)
  relation  same, spec, gen, meth, nomatch, std, none  (the seven relations of the Track A prompt)
  refs      comma-separated: c6 (every source row the run read for the statement), c6=1+3 (those rows), lead=1+2,
            bib=Key@locator (a work of the bibliography, at a locator), new=Key (a work added in NEWWORKS below),
            lean=<module or declaration> (the anonymous 6-8 Dec Lean development), art (this article), expo=<locator>
  detail    the relation in a few words (printed in the credit line), LaTeX allowed.
Human sources are printed with authors, title, year, locator and \\cite key; works not yet in the bibliography are added to
the batch's bibliography (title, authors, year from the reading receipt or NEWWORKS)."""
import csv
import io
import json
import os
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")
BASE = "<local>/Documents_bulk/res_human_1_hexagon_v1"
UND = json.load(open(BASE + "/claude_track_a/UNDECIDED.json", encoding="utf-8"))
# Gemini's bibliography as it stood before the first Claude batch (the aggregated one now holds Claude's works too)
BIB = json.load(open(BASE + "/claude_track_a/BIB_GEMINI_BASE.json", encoding="utf-8"))
ANON = "work:anonymous-resolution-2026"
REL = {"same": "same_result", "spec": "special_case_or_consequence", "gen": "generalizes", "meth": "same_idea_or_method",
       "nomatch": "no_real_match", "std": "standard", "none": "no_human_source_found"}
ORI = {"H": "human_source", "A": "ai_origin", "B": "both"}
# works added by hand (key -> authors, title, venue, year, url); filled as batches need them
NEWWORKS_PATH = BASE + "/claude_track_a/NEWWORKS.json"
NEWWORKS = json.load(open(NEWWORKS_PATH, encoding="utf-8")) if os.path.exists(NEWWORKS_PATH) else {}


def kind(u):
    return "c6" if u["c6_sources"] else ("lead" if u["leads"] else "none")


def norm(s):
    s = re.sub("[’‘'`´«»“”]", " ", s or "")  # d'un and d’un alike
    return re.sub(r"[^a-z0-9]+", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()).strip()


BIB_BY_TITLE = {norm(e["title"]): e for e in BIB}
BIB_BY_KEY = {e["key"]: e for e in BIB}

GREEK = {"α": "alpha", "β": "beta", "γ": "gamma", "δ": "delta", "ε": "varepsilon", "ζ": "zeta", "η": "eta", "θ": "theta",
         "κ": "kappa", "λ": "lambda", "μ": "mu", "ν": "nu", "ξ": "xi", "π": "pi", "ρ": "rho", "σ": "sigma", "τ": "tau",
         "φ": "varphi", "χ": "chi", "ψ": "psi", "ω": "omega", "Γ": "Gamma", "Δ": "Delta", "Λ": "Lambda", "Π": "Pi",
         "Σ": "Sigma", "Φ": "Phi", "Ω": "Omega"}
SUB = dict(zip("₀₁₂₃₄₅₆₇₈₉", "0123456789"))
SUP = dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789"))
PLAIN = {"«": "\\guillemotleft{}", "»": "\\guillemotright{}"," ": "~", "–": "--", "—": "---", "’": "'", "‘": "`", "“": "``", "”": "''", "…": "\\dots{}", "×": "$\\times$",
         "≤": "$\\le$", "≥": "$\\ge$", "→": "$\\to$", "⇒": "$\\Rightarrow$", "⇔": "$\\Leftrightarrow$","⊂": "$\\subset$", "⊆": "$\\subseteq$", "∈": "$\\in$", "≠": "$\\ne$",
         "·": "$\\cdot$", "−": "-", "§": "\\S{}", "\u00a0": "~", "′": "$'$", "∞": "$\\infty$", "⊗": "$\\otimes$",
         "ℚ": "$\\mathbb Q$", "ℤ": "$\\mathbb Z$", "ℝ": "$\\mathbb R$", "ℕ": "$\\mathbb N$", "ℂ": "$\\mathbb C$",
         "ℓ": "$\\ell$", "∘": "$\\circ$", "⟨": "$\\langle$", "⟩": "$\\rangle$", "∩": "$\\cap$", "∪": "$\\cup$"}
ACC = {"\u0301": "\\'", "\u0300": "\\`", "\u0308": '\\"', "\u0302": "\\^", "\u0303": "\\~", "\u0327": "\\c", "\u030c": "\\v",
       "\u0306": "\\u", "\u0328": "\\k", "\u0304": "\\="}


def tex(s):
    """C6's plain text (Unicode) to LaTeX text; refuses what it cannot convert."""
    out = []
    s = s.replace("\\", "\\textbackslash{}") if False else s
    for ch in s:
        if ch in "&%#_":
            out.append("\\" + ch)
        elif ch == "$" or ch == "{" or ch == "}" or ch == "^" or ch == "\\":
            out.append(ch)
        elif ord(ch) < 128:
            out.append(ch)
        elif ch in PLAIN:
            out.append(PLAIN[ch])
        elif ch in GREEK:
            out.append("$\\%s$" % GREEK[ch])
        elif ch in SUB:
            out.append("$_{%s}$" % SUB[ch])
        elif ch in SUP:
            out.append("$^{%s}$" % SUP[ch])
        else:
            d = unicodedata.normalize("NFD", ch)
            if len(d) == 2 and d[1] in ACC and ord(d[0]) < 128:
                out.append("{%s%s}" % (ACC[d[1]], d[0]) if ACC[d[1]] in ("\\c", "\\k") else "{%s{%s}}" % (ACC[d[1]], d[0]))
            elif ch == "ł":
                out.append("{\\l}")
            elif ch == "ø":
                out.append("{\\o}")
            elif ch == "ß":
                out.append("{\\ss}")
            elif ch == "æ":
                out.append("{\\ae}")
            elif ch == "ı":
                out.append("{\\i}")
            else:
                raise ValueError("cannot convert %r in %r" % (ch, s[:80]))
    t = "".join(out)
    return re.sub(r"\$\$", "", t)


def year_of(*ss):
    for s in ss:
        s = re.sub(r"(arXiv[: ]?\s*\S+|\b\d{4}\.\d{4,5}(v\d+)?\b|doi[: ]\S+|10\.\d{4,}/\S+)", " ", s or "")  # identifiers are not years
        m = re.findall(r"(?<![\d.])(1[6-9]\d\d|20[0-2]\d)(?![\d])", s)
        if m:
            return m[0]
    return ""


MADE = {}  # works created in this run of the composer and in earlier Claude batches: key -> entry


def _load_made(skip=None):
    import glob
    for p in sorted(glob.glob(BASE + "/monograph_work/track_a/results/A_[3-9][0-9].json")):
        if skip and p.replace("\\", "/").endswith("/" + skip):
            continue  # the batch being rewritten: its old entries are not evidence
        d = json.load(open(p, encoding="utf-8"))
        if d.get("worker", "").startswith("Claude"):
            for e in d.get("bibliography", []):
                if e["key"] not in BIB_BY_KEY:
                    MADE.setdefault(e["key"], e)


def surnames(names):
    return {w for w in norm(names).split() if len(w) > 1} - {"and", "the", "project", "authors", "stacks", "de", "van", "von", "et", "al"}


def split_citation(names, title):
    """C6 sometimes puts a whole citation in the title field: 'James Ax, Zeros of ..., J. Algebra 15 (1970), 417-428'."""
    segs = [s.strip() for s in title.split(", ")]
    sn = surnames(names)
    i = 0
    while i < len(segs) - 1 and sn & surnames(segs[i]):
        i += 1  # author segments ('Bhargav Bhatt', 'Matthew Morrow and Peter Scholze')
    if i > 0 and not norm(segs[i]).startswith(("j ", "trans ", "proc ")):
        return segs[i]
    if i == 0 and len(segs) > 1:
        # a title followed by its identifiers or date: 'The defect, arXiv:1004.2135v1, 13 Apr 2010'
        cut = [k for k in range(1, len(segs)) if re.match(r"(arXiv|\d{1,2} [A-Z][a-z]{2,}\.? \d{4}|(1[6-9]|20)\d\d\b)", segs[k])]
        if cut:
            return ", ".join(segs[:cut[0]])
    return title


def citation_authors(names, title):
    """the author segments of a whole citation in the title field ('Vincent Cossart, Uwe Jannsen and Shuji Saito')"""
    segs = [s.strip() for s in title.split(", ")]
    sn = surnames(names)
    i = 0
    while i < len(segs) - 1 and sn & surnames(segs[i]):
        i += 1
    return ", ".join(segs[:i]) if i > 0 else ""


def _is_errata(t):
    return t.startswith(("errata", "erratum", "corrigendum", "addendum"))


def find_known(names, title):
    nt = norm(title)
    if len(nt) < 6:
        return None, None
    sn = surnames(names)
    for pool in (BIB, list(MADE.values()) + [dict(v, key=k) for k, v in NEWWORKS.items()]):
        for e in pool:
            et = norm(e.get("title", ""))
            if len(et) < 6:
                continue
            if _is_errata(et) != _is_errata(nt):
                continue  # an erratum is a work of its own, not the paper it corrects
            same = et == nt or ((et in nt or nt in et) and min(len(et), len(nt)) >= 12)
            if same and (sn & surnames(e.get("authors", "")) if sn else et == nt):
                return e["key"], e
    return None, None


def key_for(names, title, yr):
    if "stacks project" in norm(names + " " + title):
        return "Stacks", BIB_BY_KEY.get("Stacks")
    k0, e0 = find_known(names, title)
    if k0:
        return k0, (e0 if k0 in BIB_BY_KEY else None)
    e = BIB_BY_TITLE.get(norm(title))
    if e:
        return e["key"], e
    sur = norm(names.split(",")[0].split(" and ")[0].split(";")[0]).split()
    words = [w for w in norm(title).split() if len(w) > 1 and w not in ("an", "the", "on", "of", "and", "in", "to", "for", "some")]
    k = (sur[-1].capitalize() if sur else "Anon") + (words[0].capitalize() if words else "") + (yr[-2:] if yr else "")
    for nk, e in NEWWORKS.items():
        if norm(e.get("title", "")) == norm(title):
            return nk, None
    base, i = k, 1
    while k in BIB_BY_KEY and norm(BIB_BY_KEY[k]["title"]) != norm(title):
        i += 1
        k = base + str(i)
    return k, None


def human_from_row(s):
    """one source row (C6's PROVENANCE.tsv, or a batch lead) as a human-source entry"""
    names, full, loc = s.get("names", "").strip(), s.get("sources", "").strip(), s.get("locators", "").strip()
    title = split_citation(names, full)
    if title != full and (len(names.split()) == 1 or ";" in names):
        names = citation_authors(names, full) or names  # 'Ax' or 'Cossart;Jannsen;Saito': the full names are in the citation
    url = (s.get("read") or s.get("url") or "").split(" · ")[0].strip()
    yr = year_of(full, loc)  # never the reading receipt's date
    mch = re.match(r"^Valuation Theory, (Chapter \d+)", title)
    mch2 = re.search(r", (Chapter \d+), online", full)
    if (mch or mch2) and "Kuhlmann" in names + full:
        # the chapters of Kuhlmann's book in preparation are one work; the chapter goes into the locator
        chap = mch.group(1) if mch else "%s (%s)" % (mch2.group(1), title)
        title, loc, yr = "Valuation Theory", chap + ", " + loc, ""
        key, e = "KuhlmannValuationTheory", None
    else:
        key, e = key_for(names, title, yr)
    if key in MADE and key not in BIB_BY_KEY and key not in NEWWORKS:
        m = MADE[key]
        return {"bibkey": key, "authors": m["authors"], "title": m["title"], "year": m.get("year", ""), "locator": loc,
                "url": m.get("url", ""), "_new": True}
    if key == "Stacks":
        return {"bibkey": "Stacks", "authors": "The Stacks Project Authors", "title": "The Stacks Project", "year": "",
                "locator": loc, "url": url if url.startswith("http") else "https://stacks.math.columbia.edu"}
    if e:
        return {"bibkey": key, "authors": e["authors"], "title": e["title"], "year": e.get("year", ""), "locator": loc,
                "url": e.get("url", "") or url}
    nw = NEWWORKS.get(key, {})
    h = {"bibkey": key, "authors": nw.get("authors", names), "title": nw.get("title", title), "year": nw.get("year", yr),
         "locator": loc, "url": nw.get("url", url if url.startswith("http") else ""), "_new": True}
    MADE[key] = {"key": key, "authors": h["authors"], "title": h["title"], "venue": nw.get("venue", ""), "year": h["year"], "url": h["url"]}
    return h


def dedup_loc(loc):
    """C6 sometimes repeats a locator: 'Example 10.119.5, Tag 00PB Example 10.119.5, tag 00PB'"""
    n = len(loc)
    for k in range(max(1, n // 2 - 3), min(n, n // 2 + 4)):
        if loc[:k].strip().lower() == loc[k:].strip().lower():
            return loc[:k].strip()
    return loc


def cite_loc(h):
    loc = tex(dedup_loc(h["locator"]))
    if h["bibkey"] == "Stacks":
        return re.sub(r"^(The )?Stacks Project,?\s*", "", loc)
    loc = loc.replace(tex(h["title"]) + ", ", "") if loc.startswith(tex(h["title"])) else loc
    return re.sub(r"\.?\s*GDZ PPN\S*.*$", "", loc)  # the run's scan locator is not part of the citation


def cite_head(h):
    if h["bibkey"] == "Stacks":
        return "Stacks Project"
    yr = " (%s)" % h["year"] if h["year"] else ""
    return "%s, \\textit{%s}%s" % (tex(h["authors"]), tex(h["title"]), yr)


def cite_text(h):
    return "%s, %s, \\cite{%s}" % (cite_head(h), cite_loc(h), h["bibkey"])


def cite_works(hs):
    # one citation per work: its locators joined, in the order the rows give them
    groups = []
    for h in hs:
        for g in groups:
            if g[0]["bibkey"] == h["bibkey"]:
                g.append(h)
                break
        else:
            groups.append([h])
    out = []
    for g in groups:
        locs = []
        for h in g:
            l = cite_loc(h)
            if l and l not in locs:
                locs.append(l)
        out.append("%s, %s, \\cite{%s}" % (cite_head(g[0]), "; ".join(locs), g[0]["bibkey"]))
    return "; ".join(out)


def view(k, start, n):
    us = [u for u in UND if kind(u) == k]
    print("%d statements of kind %s; showing %d-%d" % (len(us), k, start, min(len(us), start + n - 1)))
    for i, u in enumerate(us[start - 1:start - 1 + n], start):
        st = re.sub(r"\\label\{[^}]*\}", "", u["statement_tex"])
        st = re.sub(r"\\(begin|end)\{(theorem|lemma|proposition|corollary|remark|definition)\}(\[[^\]]*\])?", "", st)
        st = re.sub(r"\s+", " ", st).strip()
        pf = re.sub(r"\s+", " ", re.sub(r"\\(begin|end)\{proof\}", "", u["proof_tex"])).strip()
        print("\n[%d] %s %s {%s} %s (%s)" % (i, u["env"], u["number"], u["label"], u["title"], u["chapter"]))
        print("  S: " + st[:700])
        if k != "c6":
            print("  P: " + pf[:500])
        seen = set()
        for j, s in enumerate(u["c6_sources"], 1):
            sig = (norm(s["sources"])[:40], norm(s["locators"])[:40])
            if sig in seen:
                continue
            seen.add(sig)
            print("  c6=%d [%s] %s | %s | %s | %s" % (j, s["role"], s["names"][:40], s["sources"][:70], s["locators"][:110],
                                                   s["new_and_whose"][:120]))
        for j, l in enumerate(u["leads"], 1):
            print("  lead=%d [%s] %s | %s | %s | %s" % (j, l.get("role", ""), l.get("names", "")[:60], (l.get("sources") or "")[:90],
                                                     (l.get("locators") or "")[:120], (l.get("note") or "")[:200]))


def compose(path, nn, k):
    _load_made("A_%s.json" % nn)
    by = {u["label"]: u for u in UND}
    stmts, bib = [], {}
    for ln in open(path, encoding="utf-8"):
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        parts = [p.strip() for p in ln.split("|")]
        assert len(parts) == 5, ln
        lab, ori, rel, refs, detail = parts
        u = by[lab]
        humans, ai = [], []
        for r in [x.strip() for x in refs.split(",") if x.strip()]:
            if r == "c6":
                humans += [human_from_row(s) for s in u["c6_sources"]]
            elif r.startswith("c6="):
                humans += [human_from_row(u["c6_sources"][int(i) - 1]) for i in r[3:].split("+")]
            elif r.startswith("lead="):
                humans += [human_from_row(u["leads"][int(i) - 1]) for i in r[5:].split("+")]
            elif r.startswith("bib="):
                key, loc = r[4:].split("@", 1)
                e = BIB_BY_KEY.get(key) or NEWWORKS.get(key)
                assert e, "unknown bib key " + key
                humans.append({"bibkey": key, "authors": e["authors"], "title": e["title"], "year": e.get("year", ""),
                               "locator": loc, "url": e.get("url", ""), "_new": key not in BIB_BY_KEY})
            elif r == "lean":
                ai.append("6--8 Dec Lean development")
            elif r.startswith("lean="):
                ai.append("6--8 Dec Lean development (\\texttt{%s})" % r[5:].replace("_", "\\_"))
            elif r == "art":
                ai.append("this article")
            elif r.startswith("expo="):
                ai.append(r[5:])
            else:
                raise ValueError("bad ref " + r)
        # one entry per work and locator
        seen, hs = set(), []
        for h in humans:
            t = (h["bibkey"], h["locator"])
            if t not in seen:
                seen.add(t)
                hs.append(h)
        for h in hs:
            if h.get("_new") or h["bibkey"] not in BIB_BY_KEY:
                e = NEWWORKS.get(h["bibkey"], {})
                bib[h["bibkey"]] = {"key": h["bibkey"], "authors": e.get("authors", h["authors"]), "title": e.get("title", h["title"]),
                                    "venue": e.get("venue", ""), "year": e.get("year", h["year"]), "url": e.get("url", h["url"])}
            else:
                bib[h["bibkey"]] = BIB_BY_KEY[h["bibkey"]]
        hum = cite_works(hs)
        origin = ORI[ori]
        if origin == "human_source":
            assert hs, lab
            line = "\\noindent\\textit{Provenance.} %s (%s)." % (hum, detail)
        elif origin == "both":
            assert hs and ai, lab
            cite = ("~\\cite{%s}" % ANON) if any(not x.startswith("this article") for x in ai) else ""
            line = "\\noindent\\textit{Provenance.} %s (%s); AI adaptation: %s%s." % (hum, detail, " and ".join(ai), cite)
        else:
            assert ai, lab
            pre = "AI origin (no human antecedent found)" if REL[rel] == "no_human_source_found" else "AI origin"
            cite = ("~\\cite{%s}" % ANON) if any(not x.startswith("this article") for x in ai) else ""
            line = "\\noindent\\textit{Provenance.} %s: %s (%s)%s" % (pre, " and ".join(ai), detail, cite)
            line += ("; human results used in the proof: %s." % hum) if hs else "."
        stmts.append({"label": lab, "c6_number": u["number"], "chapter": u["chapter"], "origin_category": origin,
                      "relation": REL[rel], "human_sources": [{k2: h[k2] for k2 in ("bibkey", "authors", "title", "year", "locator", "url")} for h in hs],
                      "ai_origin_source": " and ".join(ai) if origin != "human_source" else "", "relation_detail": detail,
                      "proof_strategy_credit": "", "proof_method_line_tex": "",
                      "searched_sources": {"c6": "the writing run's own reading receipts (RES_HUMAN_1/PROVENANCE.tsv)",
                                           "lead": "the source register's leads, checked against the statement",
                                           "none": "the article's chapter and the literature named in the detail"}[k] if origin != "human_source" else "",
                      "credit_line_tex": line, "verified_leads_notes": ""})
    out = {"batch_id": "A_%s" % nn, "date": "2026-12-12", "worker": "Claude Opus 5.5 at effort max",
           "check_type": {"c6": "comparison with the writing run's reading of the source",
                          "lead": "comparison with the source register's lead",
                          "none": "literature decision"}[k],
           "statements": stmts, "chapter_strategy_credits": [], "method_credits": [], "definition_credits": [],
           "bibliography": sorted(bib.values(), key=lambda e: e["key"])}
    p = BASE + "/monograph_work/track_a/results/A_%s.json" % nn
    assert not os.path.exists(p) or json.load(open(p, encoding="utf-8")).get("worker", "").startswith("Claude"), "would overwrite " + p
    json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    newk = [k2 for k2 in bib if k2 not in BIB_BY_KEY]
    print("wrote %s: %d statements, %d works (%d new: %s)" % (p, len(stmts), len(bib), len(newk), ", ".join(newk)))
    for e in bib.values():
        if e["key"] not in BIB_BY_KEY and not e.get("year"):
            print("  NO YEAR:", e["key"], "|", e["authors"][:50], "|", e["title"][:80])


if __name__ == "__main__":
    if sys.argv[1] == "view":
        view(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif sys.argv[1] == "compose":
        compose(sys.argv[2], sys.argv[3], sys.argv[4])
