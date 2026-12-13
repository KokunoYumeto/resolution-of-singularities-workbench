#!/bin/sh
set -eu
cd "$(dirname "$0")"
for pass in 1 2 3 4 5
do
  pdflatex -no-shell-escape -file-line-error -halt-on-error -interaction=nonstopmode book.tex > book-build.log || { tail -n 40 book-build.log; exit 1; }
  if [ "$pass" -ge 3 ] && cmp -s book.aux book-last.aux && ! grep -Eq 'undefined references|undefined citations|multiply defined|Rerun to get|Label\(s\) may have changed|has been referenced but does not exist|destination with the same identifier' book.log
  then
    grep 'Output written' book.log
    exit 0
  fi
  cp book.aux book-last.aux
done
echo 'The references have not settled. See book.log.' >&2
exit 1
