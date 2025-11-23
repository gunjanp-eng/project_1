#!/bin/bash
set -e

SAMPLE="shuf"
SELECTION_FILE="input/standard_selection.tsv"
INPUT_DIR="input/"
OUTPUT_DIR="sorted_bed_file_per_sample/"

mkdir -p "$OUTPUT_DIR"

MERGED_FILE="${OUTPUT_DIR}/${SAMPLE}.merged.bed"

zcat ${INPUT_DIR}/${SAMPLE}.*.bed.gz > "$MERGED_FILE"

SORTED_FILE="${OUTPUT_DIR}/X.standard.bed"

python3 scripts/sort_bed_by_selection.py --input "$MERGED_FILE" --selection "$SELECTION_FILE" --output "$SORTED_FILE"

rm "$MERGED_FILE"
