# jeret

jeret exists because hidden files on file paths kept going wrong in our scripts.

Hidden files checks for file paths (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Setup

```sh
pip install git+https://github.com/tahuq/jeret
```

Zero dependencies; requires Python 3.10 or newer.

## Quick start

```sh
python -m jeret sample.path
```

From code:

```python
from main import run

code = run(["--json", "sample.path"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## Command-line options

| Option | Effect |
|---|---|
| `--json` | emit a JSON array of findings |
| `--first N` | check only the first N paths |
| `--apply` | write fixes to a new file |
| `--stop` | halt after the first failing check |
| `--from-stdin` | take input on standard input |

## The problem

Case-insensitive file systems make Readme.md and README.md collide. That alone justifies a check. Add the fact that path length limits differ between systems and APIs.

## Checks

- Windows accepts both slashes but some APIs only one.
- Symlinks can make two different paths point to one file.
- Unicode file names may be stored in NFC or NFD depending on the OS.

## Common questions

**CI friendly?**
Yes; exit status plus optional JSON.

**Why not a full framework?**
This is meant to be dropped into a script without adding a dependency tree.


## Reporting issues

Open an issue with the smallest path that shows the problem.

## Reference

Case-insensitive file systems make Readme.md and README.md collide. Path length limits differ between systems and APIs. Windows accepts both slashes but some APIs only one. Symlinks can make two different paths point to one file. Unicode file names may be stored in NFC or NFD depending on the OS. Reserved names like CON and NUL cannot be files on Windows.

## Example run

```
[OK] jeret path=1 case-insensitive file systems make Readme.md and README.md c
[OK] jeret path=2 path length limits differ between systems and APIs
[FIXABLE] jeret path=3 Windows accepts both slashes but some APIs only one
[OK] jeret path=4 symlinks can make two different paths point to one file
[WARN] jeret path=5 Unicode file names may be stored in NFC or NFD depending on 
[WARN] jeret path=6 reserved names like CON and NUL cannot be files on Windows
[FIXABLE] jeret path=7 case-insensitive file systems make Readme.md and README.md c
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Stable ordering of results. Fails closed; options open it up. Unclear input is flagged rather than interpreted.

## Releases

- No release yet.
