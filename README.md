# bezek

Three releases were lost to confusion over how far a DNS wildcard reaches, so I made bezek, a lone TypeScript script.

bezek: TypeScript checker of how far wildcard entries in DNS extend

## More docs

- [How to drive it](./USAGE.md)
- [Why it is built so](./DESIGN.md)

## Getting it

```sh
npm i github:gomyx/bezek
```

One module needing only what the platform ships. Node 20 at the least.

## Running it

```sh
npx bezek zone.dns
```

Inside a script:

```ts
import { run as probe } from "./index";

process.exitCode = probe(["--fail-fast", "zone.dns"]);
```

Status: 0 nothing found, 1 issues present, 2 file could not be read.

## Command switches

| Switch | Result |
|---|---|
| `--fail-fast` | stop at the first finding |
| `--write` | save a repaired copy as <input>.fixed |
| `--format ndjson` | one JSON object per finding |
| `--limit N` | inspect at most N records |

## Motivation

The short version: wildcard records do not match names that exist with other types. Also, a CNAME cannot coexist with other records at the same name.

## Faults detected

- TTLs are cached by resolvers, so lowering one takes effect only after the old TTL.
- SPF allows at most 10 DNS lookups during evaluation.
- TXT records longer than 255 bytes are split into several strings.

## Questions

**Is there a size ceiling?**
Entries are read singly, therefore disk capacity matters long before memory.

**Will it modify my DNS records?**
No. `--write` creates a separate file and leaves the original alone.

**What is gained by a single module?**
Anyone can copy it into a project and audit it over a coffee.

**Does it work in pipelines?**
That is the main use. Check the exit code, or parse the ndjson.


## Contributing

A patch accompanied by a sample case is simple to accept.

## Notes on DNS records

Wildcard records do not match names that exist with other types. A CNAME cannot coexist with other records at the same name. TTLs are cached by resolvers, so lowering one takes effect only after the old TTL. SPF allows at most 10 DNS lookups during evaluation. TXT records longer than 255 bytes are split into several strings. Trailing dots make a name absolute; without one it may be completed with a search domain.

## Sample output

```
bezek [pass] record #1: wildcard records do not match names that exist with other ty
bezek [pass] record #2: a CNAME cannot coexist with other records at the same name
bezek [repair] record #3: TTLs are cached by resolvers, so lowering one takes effect o
bezek [pass] record #4: SPF allows at most 10 DNS lookups during evaluation
bezek [repair] record #5: TXT records longer than 255 bytes are split into several str
bezek [pass] record #6: trailing dots make a name absolute; without one it may be co
bezek [note] record #7: wildcard records do not match names that exist with other ty
```

## Tests

Each rule has a fixture under tests/ and an expected report; the runner diffs them exactly. A fixed bug gets a new fixture.

## Choices made

It begins stringent, and switches ease that. Output is ordered and reproducible. Flags only, no config file.

## History

- main: work in progress.
