#!/usr/bin/env python3
import argparse

def read_selection_order(file):
    with open(file) as f:
        return [line.strip() for line in f if line.strip()]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--selection", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    chrom_order = read_selection_order(args.selection)
    order_map = {c:i for i,c in enumerate(chrom_order)}

    filtered = []
    with open(args.input) as f:
        for line in f:
            chrom = line.split()[0]
            if chrom in order_map:
                filtered.append((order_map[chrom], line))

    sorted_lines = sorted(filtered, key=lambda x: (x[0], int(x[1].split()[1])))

    with open(args.output, "w") as out:
        for _, line in sorted_lines:
            out.write(line)

if __name__ == "__main__":
    main()
