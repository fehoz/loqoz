"""loqoz: compact text utility for trim blocks (python)"""
import sys

def run(args: list[str]) -> int:
    print("loqoz: trim-blocks ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
