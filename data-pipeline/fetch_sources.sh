#!/usr/bin/env bash
# Download the open sources used by the pipeline into raw/ (not committed).
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p raw/onet raw/eloundou

# O*NET 29.1 database, text format. CC BY 4.0. https://www.onetcenter.org/database.html
curl -fsSL -o raw/onet/onet.zip https://www.onetcenter.org/dl_files/database/db_29_1_text.zip
unzip -q -o raw/onet/onet.zip -d raw/onet

# Eloundou, Manning, Mishkin & Rock (2024), "GPTs are GPTs", Science 384(6702).
# Occupation-level exposure ratings published by the authors.
curl -fsSL -o raw/eloundou/occ_level.csv \
  https://raw.githubusercontent.com/openai/GPTs-are-GPTs/main/data/occ_level.csv
