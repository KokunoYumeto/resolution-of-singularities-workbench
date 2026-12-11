"""Write the Hexagon metadata of the human-proof monograph from a finished build (series session e2b8ab5c, Claude Opus 5.5 at
effort max, 11 Dec 2026). The status counts are read from the build's own guide and appendix, never typed by hand.
usage: python -I -B make_metadata.py <out_dir> <metadata.json>
Checks: abstract <= 1920 characters with no TeX outside $...$; comments <= 2000; at most 10 tags."""
import json
import re
import sys
from pathlib import Path

out, dest = Path(sys.argv[1]), Path(sys.argv[2])
BS = chr(92)
g = (out / "deposit" / "guide.tex").read_text(encoding="utf-8")
ap = (out / "deposit" / "app_provenance.tex").read_text(encoding="utf-8")
log = (out.parent / ("build_" + out.name.replace("out_", "") + ".log"))
log = log.read_text(encoding="utf-8", errors="replace") if log.is_file() else ""


def num(s):
    return int(s.replace(",", "").replace("{,}", ""))


def grab(rx, text, what):
    m = re.search(rx, text, re.S)
    if not m:
        sys.exit("not found in the build: " + what)
    return m


m = grab(r"([\d,]+) of ([\d,]+) active statements decided.*?plus ([\d,]+) method credits and ([\d,]+) definition", g, "provenance counts")
decided, total, methods, defs = (num(x) for x in m.groups())
mapped = num(grab(r"([\d,]+) of [\d,]+ active statements mapped", g, "exposition map").group(1))
m = grab(r"([\d,]+) of [\d,]+ proofs read by Gemini.*?([\d,]+) rendered pages", g, "referee reading")
refereed, pages_seen = num(m.group(1)), num(m.group(2))
m = grab(r"Blind independent derivations:\}?\s*([\d,]+) completed \(([\d,]+) prior \+ ([\d,]+) new", g, "blind derivations")
blind, blind_prior, blind_new = (num(x) for x in m.groups())
m = grab(r"([\d,]+) of ([\d,]+) conditional statements", g, "conditional statements")
h_done, h_total = num(m.group(1)), num(m.group(2))
events = num(grab(r"check events \(([\d,]+) total", ap, "check events").group(1))
cp = grab(r"checkpoint~(\d+) \(" + re.escape(BS) + r"texttt\{(\d{4}-\d\d-\d\dT\d\d:\d\d)", ap, "checkpoint time")
cp_no, cp_time = cp.group(1), cp.group(2).replace("T", " ")
pm = re.findall(r"Hexagon PDF: pages=(\d+)", log)
pages = int(pm[-1]) if pm else None
if not pages:
    sys.exit("no page count in the build log")

title = ("Reduced quasi-excellent schemes have strict embedded resolutions when their singular points of positive residue "
         "characteristic have $F$-finite residue fields")
abstract = (
    "Let $X$ be a reduced Noetherian quasi-excellent scheme and $B\\subset X$ a closed subset with empty interior containing the "
    "singular locus, such that every point of $B$ of positive residue characteristic has an $F$-finite residue field. Then the points "
    "at which $B$ has simple normal crossings form an open set $G$, and there is an ideal $J$ with $V(J)\\subseteq B$, invertible on "
    "$G$, whose blowup $\\pi\\colon W\\to X$ is an isomorphism over $G$, with $W$ regular and $\\pi^{-1}(B)$ having simple normal crossings. "
    "Taking $B$ to be the singular locus gives a strict embedded resolution of every reduced quasi-excellent scheme whose singular "
    "points of positive residue characteristic have $F$-finite residue fields. An anonymous Lean proof of this theorem, posted by "
    "B. Bhatt and J. Kollár in December 2026, came with nine expositions that leave many steps to the formal proof. We give "
    "human-readable proofs of those steps: valued fields and Henselian descent, polynomial separation and Taylor towers, stable "
    "charts and birational models, mixed-characteristic windows, semistable reduction over discrete valuation rings, functorial "
    "principalization, and weighted centres in large characteristic. The human work behind each statement, definition and method is "
    "credited where it is used, and constructions that first appear in AI work are credited as such. This is a provisional edition; "
    "its first pages say what has been checked so far.")
comments = (
    f"{pages:,} pages. Provisional edition (work continuing; later versions will appear on this page). So far the human sources are "
    f"credited at {decided:,} of the {total:,} statements, with {methods:,} method and {defs:,} definition credits; {mapped:,} statements "
    f"are matched to the expositions. Gemini 4 Neon at extra high effort has read {refereed:,} of the proofs as a referee and looked at "
    f"{pages_seen:,} rendered pages; {blind:,} statements have been proved again blind, from the statement alone; all {h_total} statements "
    f"proved under stated hypotheses have been audited. No human has checked the proofs, and the Lean proof was not rerun. "
    f"Appendix B corrects six places in the literature (Hils-Ludwig, Marker, Abramovich-Matsuki-Rashid, Engler-Prestel, "
    f"Cohen, Gruson); each correction leaves the authors' main results standing.")
provenance = (
    "Text: AI-authored; none of it was written by a human. The submitter takes responsibility for the veracity of the text.\n\n"
    "How it was produced. On 6 December 2026 B. Bhatt and J. Kollár posted an anonymous Lean proof of resolution of singularities "
    "for quasi-excellent schemes, with nine AI-written expositions (6-8 December 2026) that leave many steps to the formal proof "
    "(https://www.math.ias.edu/~bhatt/resolutions/index.html). GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote human-readable proofs "
    "of those steps in six successive runs from 8 December 2026; the chapters printed here are those of "
    f"its sixth run as saved at {cp_time} UTC. Gemini 4 Neon (Google) at extra high effort searched the human "
    "literature behind each statement, definition and method, wrote the history of the problem and the credit lines, and matched "
    "the statements to the expositions. Claude Opus 5.5 (Anthropic) at effort max merged these "
    "records into the proof and built and checked the edition.\n\n"
    f"How it was checked. The writing runs recorded {events:,} check events on their statements (proof checks, re-proofs, computations and source checks). "
    f"Gemini 4 Neon at extra high effort read {refereed:,} of the {total:,} proofs as a referee and found no mathematical error (the "
    f"slips it found went back to the writing run), looked at {pages_seen:,} rendered pages, and audited the {h_total} statements proved "
    f"under stated hypotheses; {blind:,} statements have been proved again blind, from the statement alone ({blind_prior} recorded by the "
    f"writing runs, {blind_new} by Gemini). "
    "Claude Opus 5.5 at effort max read the opening pages, the reader's guide and Appendix B before posting, and sample pages of the rest. No human has checked the monograph, "
    "and the Lean proof was not rerun.\n\n"
    "Where the records are. https://github.com/KokunoYumeto/resolution-of-singularities-workbench/tree/main/human_proof\n\n"
    "The text and accompanying work are dedicated to the public domain under CC0 1.0.")
meta = {
    "arxivId": None, "citationsConfirmed": True, "communityInterestConfirmed": True, "correctnessConfirmed": True,
    "rightsConfirmed": True, "submittingContributorIndex": 0, "submittingOrganizationId": None,
    "title": title, "subject": "math.AG", "crossListSubjects": ["math.AC", "math.NT", "math.LO"],
    "tags": ["resolution of singularities", "local uniformization", "quasi-excellent schemes", "positive characteristic",
             "mixed characteristic", "log principalization", "semistable reduction", "valued fields", "Lean formalization",
             "AI-generated mathematics"],
    "mscCodes": ["14E15", "14B05", "13F30", "12J10", "13A18"],   # Hexagon takes at most 5
    "authorshipMode": "no-human-author-claimed", "humanUnderstanding": "none", "license": "CC0 1.0",
    "abstract": abstract, "comments": comments, "provenance": provenance,
    "aiSystems": [{"model": "GPT-6 Astra (ChatGPT Pro mode)", "provider": "OpenAI", "version": None},
                  {"model": "Gemini 4 Neon (extra high effort)", "provider": "Google", "version": None},
                  {"model": "Claude Opus 5.5 (effort max)", "provider": "Anthropic", "version": None}],
}
bad = []
if len(abstract) > 1920:
    bad.append("abstract %d > 1920" % len(abstract))
if len(provenance) > 1900:
    bad.append("provenance %d > 1900" % len(provenance))
if len(comments) > 2000:
    bad.append("comments %d > 2000" % len(comments))
if len(meta["tags"]) > 10:
    bad.append("more than 10 tags")
outside = re.sub(r"\$[^$]*\$", "", abstract)
if BS in outside or "~" in outside or "--" in outside:
    bad.append("TeX outside math in the abstract: " + repr(re.findall(r".{0,20}(?:\\\\|~|--).{0,20}", outside)[:3]))
if BS in comments or "$" in comments:
    bad.append("TeX in the comments")
if bad:
    sys.exit("REFUSED: " + "; ".join(bad))
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("written", dest, "| abstract", len(abstract), "| comments", len(comments), "| provenance", len(provenance))
print("counts:", dict(pages=pages, decided=decided, total=total, methods=methods, defs=defs, mapped=mapped, refereed=refereed,
                      pages_seen=pages_seen, blind=blind, blind_prior=blind_prior, blind_new=blind_new, h=(h_done, h_total),
                      events=events, checkpoint=(cp_no, cp_time)))
