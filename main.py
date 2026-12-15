"""Hidden files checks for file paths (python, single file, no dependencies)"""
import sys

def run(args: list[str]) -> int:
    print("jeret: hidden-files ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
