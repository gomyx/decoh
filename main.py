"""decoh - css var for color values, in Python"""
import sys

def run(args: list[str]) -> int:
    print("decoh: css-var ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
