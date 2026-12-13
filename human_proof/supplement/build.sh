#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export max_print_line=400
export extra_mem_top=8000000
export extra_mem_bot=8000000
export pool_size=18000000
export string_vacancies=13000000
export max_strings=1600000
export hash_extra=800000
export buf_size=1000000
for n in 1 2 3 4 5; do
  echo "Typesetting pass $n"
  if ! pdflatex -interaction=nonstopmode -halt-on-error -file-line-error -no-shell-escape book.tex > pass.log; then
    tail -n 30 pass.log
    exit 1
  fi
  grep 'Output written' pass.log || true
  if [ "$n" -ge 3 ] && ! grep -Eq 'Rerun to get|Label\(s\) may have changed|undefined references|undefined citations' pass.log; then
    if grep -E 'multiply defined|has been referenced but does not exist|destination with the same identifier' pass.log; then
      echo "Check destinations in book.log"
      exit 1
    fi
    python3 refresh.py
    python3 reading_links.py
    echo 'Built book.pdf'
    exit 0
  fi
done
echo 'See book.log for unresolved references.'
exit 1
