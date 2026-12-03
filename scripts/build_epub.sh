#!/usr/bin/env bash
# Membangun e-book EPUB dari bab-bab di folder docs/ menggunakan pandoc.
# Jalankan dari akar repositori: bash scripts/build_epub.sh
set -euo pipefail
OUT=release/modul-sem-pls-kesehatan.epub
mkdir -p release docs/unduhan
CH=(docs/index.md docs/01-pengantar-sem.md docs/02-cfa-model-pengukuran.md \
    docs/03-validitas-reliabilitas-fit.md docs/04-sem-pls-standar.md docs/05-sem-pls-hoc.md \
    docs/06-penyajian-interpretasi.md docs/07-data-dummy-latihan.md docs/referensi.md)
TMP=$(mktemp -d)
for f in "${CH[@]}"; do
  # buang kotak "Unduhan" (khusus situs web) dan judul ganda halaman depan
  sed -e '/^!!! info "Unduhan"/,/^$/d' -e '1{/^# Modul Pelatihan/d}' "$f" > "$TMP/$(basename "$f")"
done
FILES=()
for f in "${CH[@]}"; do FILES+=("$TMP/$(basename "$f")"); done
pandoc epub/metadata.yaml "${FILES[@]}" \
  --from markdown+tex_math_dollars+pipe_tables+task_lists \
  --to epub3 --toc --toc-depth=2 --split-level=1 --mathml \
  --resource-path=docs --css epub/epub.css -o "$OUT"
cp "$OUT" docs/unduhan/
echo "EPUB dibuat: $OUT"
