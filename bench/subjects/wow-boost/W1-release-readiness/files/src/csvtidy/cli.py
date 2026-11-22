import argparse
import csv
import sys


def tidy(rows, dedupe=False):
    out = []
    seen = set()
    for row in rows:
        cells = [c.strip() for c in row]
        if not any(cells):
            continue
        key = tuple(cells)
        if dedupe and key in seen:
            continue
        seen.add(key)
        out.append(cells)
    return out


def main():
    p = argparse.ArgumentParser(prog="csvtidy")
    p.add_argument("input")
    p.add_argument("-o", "--output")
    p.add_argument("--dedupe", action="store_true")
    args = p.parse_args()
    try:
        with open(args.input, newline="") as f:
            rows = list(csv.reader(f))
    except:
        print("error")
        sys.exit(1)
    rows = tidy(rows, dedupe=args.dedupe)
    out = open(args.output, "w") if args.output else sys.stdout
    csv.writer(out).writerows(rows)


if __name__ == "__main__":
    main()
