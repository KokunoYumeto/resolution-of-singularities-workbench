#!/bin/sh
# Build the provisional human-proof edition from one C6 checkpoint (series session e2b8ab5c, Claude Opus 5.5 at effort max,
# 11 Dec 2026). Usage: sh build_from_checkpoint.sh NN   (NN = the checkpoint number, e.g. 05)
# 1. fetch RES_HUMAN_1_C6_checkpoint_NN.zip (or its .partNN pieces) from the Drive's top level, join, test the zip;
# 2. the records pipeline: aggregate_tracks.py (with clean_run_names.py inside), dedupe_aggregate_bib.py, verify_aggregate_cites.py,
#    credit_lines_tex.py --fix (against the previous build's preamble);
# 3. build_v1.py --provisional into out_c6_cpNN; 4. the checks: audit line, overfull boxes, bibliography sweep.
set -e
NN="$1"
[ -n "$NN" ] || { echo "usage: sh build_from_checkpoint.sh NN"; exit 2; }
W=<local>/Documents_bulk/res_human_1_hexagon_v1
R=<local>/Documents/claude_tools/rclone/rclone.exe
D=<local>/Documents_bulk/TO_SEND/PRO/14_Hexagon_series_work/returns_20261203
Z=$D/RES_HUMAN_1_C6_checkpoint_$NN.zip
echo "== $(date -u +%H:%M:%S) UTC: checkpoint $NN"
if [ ! -s "$Z" ]; then
  parts=$("$R" lsf gdrive: --files-only --include "RES_HUMAN_1_C6_checkpoint_$NN.zip*" | sort)
  echo "on the Drive: $parts"
  for p in $parts; do "$R" copyto "gdrive:$p" "$D/$p"; done
  if echo "$parts" | grep -q "\.part"; then
    cat $(ls "$D"/RES_HUMAN_1_C6_checkpoint_$NN.zip.part* | sort) > "$Z"
  fi
fi
ls -la "$Z" | awk '{print "zip bytes:", $5}'
sha256sum "$Z" | cut -c1-64
python -I -c "import zipfile,sys; z=zipfile.ZipFile(sys.argv[1]); bad=z.testzip(); print('zip test:', 'OK' if bad is None else 'BAD '+bad, '|', len(z.namelist()), 'members')" "$Z"
OUT=${OUT:-$W/out_c6_cp$NN}
PREV=$W/out_c6_cp03/build_hexagon
cd $W/monograph_work
python -I -B aggregate_tracks.py > $W/claude_checks/aggregate_cp$NN.log 2>&1
grep -E "lines changed" $W/claude_checks/aggregate_cp$NN.log || true
python -I -B $W/claude_checks/dedupe_aggregate_bib.py $W/monograph_work --write | tail -1
python -I -B $W/claude_checks/clean_run_names_tables.py $W/monograph_work --write | head -3
python -I -B $W/claude_checks/verify_aggregate_cites.py $W/monograph_work | head -2
python -I -B $W/claude_checks/credit_lines_tex.py $W/monograph_work $PREV --fix | grep -E "^(printed|fixed|  STILL)" || true
cd $W
python -I -B build_v1.py "$Z" "$OUT" --provenance-dir $W/monograph_work/aggregated --provisional > $W/build_c6_cp$NN.log 2>&1 || { echo "BUILD FAILED"; tail -20 $W/build_c6_cp$NN.log; exit 1; }
grep -E "audit=|pages=|Leak scan|mismatches|byte-reversibility|ALL DONE" $W/build_c6_cp$NN.log | cut -c1-220
python -I -B $W/claude_checks/overfull_by_file.py $OUT/build_hexagon/res_human_1_v1.log | head -1
python -I -B $W/claude_checks/bib_title_sweep.py $OUT/build_hexagon/app_bibliography.tex | grep -E "^(bibliography|German|titles with|entries with)"
echo "== $(date -u +%H:%M:%S) UTC: done; PDF $OUT/build_hexagon/res_human_1_v1.pdf"
