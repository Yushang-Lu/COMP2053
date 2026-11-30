#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

diagram_build_dir="../.build/diagrams"
mkdir -p "$diagram_build_dir" ../../images
if command -v xelatex >/dev/null 2>&1; then
  diagram_tex_engine="$(command -v xelatex)"
elif [[ -x /Library/TeX/texbin/xelatex ]]; then
  diagram_tex_engine="/Library/TeX/texbin/xelatex"
else
  echo '需要 XeLaTeX，请先配置 TeX Live 或 MacTeX。' >&2
  exit 1
fi

"$diagram_tex_engine" -interaction=nonstopmode -halt-on-error \
  -output-directory="$diagram_build_dir" main.tex
cp "$diagram_build_dir/main.pdf" ../../diagrams.pdf
if command -v pdftoppm >/dev/null 2>&1; then
  pdftoppm -f 1 -l 1 -singlefile -scale-to 2200 -png ../../diagrams.pdf ../../images/system-block
  pdftoppm -f 2 -l 2 -singlefile -scale-to 2200 -png ../../diagrams.pdf ../../images/recv-fsm
fi
