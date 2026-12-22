"""Hidden files checks for file paths (python, single file, no dependencies)"""
import sys


NAME = "jeret"


def scan(items, everything):
    out = []
    for no, text in items:
        parts = text.replace("\\", "/").split("/")
        hidden = [p for p in parts if p.startswith(".") and p not in ("", ".", "..")]
        if hidden:
            out.append((no, "hidden component(s): " + ", ".join(hidden)))
    return out


def read_source(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def parse_items(text):
    return [(no, line) for no, line in enumerate(text.splitlines(), 1) if line.strip()]


def run(args: list[str]) -> int:
    paths = []
    use_stdin = False
    i = 0
    while i < len(args):
        arg = args[i]
        if arg == "--from-stdin":
            use_stdin = True
        elif arg == "-" or not arg.startswith("--"):
            paths.append(arg)
        else:
            print(NAME + ": unsupported option " + arg, file=sys.stderr)
            return 2
        i += 1
    if use_stdin:
        paths.append("-")
    if not paths:
        print("usage: python -m %s [options] FILE..." % NAME, file=sys.stderr)
        return 2
    findings = []
    for path in paths:
        try:
            text = read_source(path)
        except (OSError, UnicodeDecodeError) as exc:
            print("%s: cannot read %s: %s" % (NAME, path, exc), file=sys.stderr)
            return 2
        src = "<stdin>" if path == "-" else path
        everything = parse_items(text)
        items = everything
        findings.extend((src, no, msg) for no, msg in sorted(scan(items, everything)))
    for src, no, msg in findings:
        print(f"{no}: {src}: {msg}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
