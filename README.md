# concept-byte

**A 64-entry semantic address space for AI agents.**

One byte. One concept. Human-readable. Machine-executable.

The same byte that means `CAUSE` in a program means `CAUSE` in a memory entry, a mesh packet, and a compression token. That is the entire idea.

---

## The Problem

AI systems talk to each other constantly — but they do it with text, opaque embedding vectors, or arbitrary integer IDs. Text is large. Vectors are uninterpretable. Integer IDs are arbitrary. None of them are portable across systems, and none of them carry human meaning in a form a machine can act on directly.

## The Solution

concept-byte defines 64 canonical concepts, each assigned a permanent byte value (0–63). The concepts cover the primitive vocabulary of computation, relation, and state — the things every program, every memory, every message must be able to express.

```
CAUSE  = 0x08   EXIST  = 0x00   BECOME = 0x10   INTENT = 0x28
```

Because the byte values are frozen, a concept-byte sequence is:

- **Compact** — 1 byte per concept, versus 5–10 bytes for a word token
- **Interoperable** — any system that knows the table can read any sequence
- **Addressable** — memory entries indexed by concept byte are retrievable by semantic proximity, not just exact match
- **Human-readable** — the canonical names (`CAUSE`, `ENTITY`, `GOAL`) are plain English

## Implementations

| Language | Install |
|----------|---------|
| Python | `pip install concept-byte` |
| Rust | `cargo add concept-byte` |
| JavaScript | `npm install concept-byte` |

## Quick Start

**Python:**
```python
from concept_byte import encode, decode, distance

seq = encode("CAUSE EXIST BECOME")
# => b'\xcb\x08\x00\x10'

print(decode(seq))
# => "CAUSE EXIST BECOME"

print(distance(0x08, 0x09))  # CAUSE vs PART_OF
# => 1
```

**Rust:**
```rust
use concept_byte::{encode, decode, distance};

let seq = encode("CAUSE EXIST BECOME");
// => vec![0xCB, 0x08, 0x00, 0x10]

let text = decode(&seq);
// => "CAUSE EXIST BECOME"
```

**JavaScript:**
```javascript
import { encode, decode, distance } from 'concept-byte';

const seq = encode("CAUSE EXIST BECOME");
// => Uint8Array [0xCB, 0x08, 0x00, 0x10]

console.log(decode(seq));
// => "CAUSE EXIST BECOME"
```

## The 64 Concepts (8×8 grid)

| Row | Byte | Name | Meaning |
|-----|------|------|---------|
| 0 | 0 | EXIST | variable declaration, presence |
| 0 | 1 | NOT_EXIST | free, delete, absence |
| 0 | 2 | SAME | equality, identity |
| 0 | 3 | DIFFERENT | inequality, distinction |
| 0 | 4 | TRUE | true literal |
| 0 | 5 | FALSE | false literal |
| 0 | 6 | NULL | null, none, empty |
| 0 | 7 | UNKNOWN | unknown, indeterminate state |
| 1 | 8 | CAUSE | if, conditional trigger |
| 1 | 9 | PART_OF | field access, membership |
| 1 | 10 | CONNECTED | pipe, arrow, link |
| 1 | 11 | OPPOSITE | not, negation |
| 1 | 12 | ENABLE | function definition |
| 1 | 13 | PREVENT | block, deny, guard |
| 1 | 14 | REQUIRE | import, dependency |
| 1 | 15 | DEPENDS_ON | type annotation, precondition |
| 2 | 16 | BECOME | assignment |
| 2 | 17 | INCREASE | increment, add |
| 2 | 18 | DECREASE | decrement, subtract |
| 2 | 19 | STAY | const, immutable |
| 2 | 20 | REPLACES | mut, reassignment |
| 2 | 21 | SUPPORTS | impl, extends |
| 2 | 22 | CONFLICTS | error, throw |
| 2 | 23 | SIMILAR | approximate match |
| 3 | 24 | BEFORE | sequencing, precedes |
| 3 | 25 | AFTER | sequencing, follows |
| 3 | 26 | NOW | async, current moment |
| 3 | 27 | HERE | self, this |
| 3 | 28 | THERE | reference, remote |
| 3 | 29 | DURING | while, concurrent |
| 3 | 30 | START | block open, begin |
| 3 | 31 | END | block close, terminate |
| 4 | 32 | ONE | singular, numeric 1 |
| 4 | 33 | MANY | array, list, plural |
| 4 | 34 | ALL | wildcard, spread, every |
| 4 | 35 | NONE | empty, Option::None |
| 4 | 36 | MORE | greater than |
| 4 | 37 | LESS | less than |
| 4 | 38 | CYCLE | for, loop, iteration |
| — | 39 | *(reserved)* | reserved hole in the grid |
| 5 | 40 | INTENT | AI intent marker |
| 5 | 41 | ENTITY | struct, record |
| 5 | 42 | STATE | enum, state machine |
| 5 | 43 | GOAL | AI goal marker |
| 5 | 44 | RELATION | link between entities |
| 5 | 45 | CHANGE | state transition |
| 5 | 46 | CONFIDENCE | certainty level |
| 5 | 47 | PRIORITY | urgency marker |
| 6 | 48 | CONTAINS | membership test |
| 6 | 49 | TYPE_OF | type keyword |
| 6 | 50 | INSTANCE_OF | runtime type check |
| 6 | 51 | NEAR | proximity |
| 6 | 52 | FAR | remote, distant |
| 6 | 53 | ABOVE | hierarchy, parent |
| 6 | 54 | BELOW | hierarchy, child |
| 6 | 55 | CENTER | central, focal |
| 7 | 56 | EDGE | mesh edge, boundary |
| 7 | 57 | INSIDE | scope, interior |
| 7 | 58 | OUTSIDE | pub, export, public |
| 7 | 59 | TOWARD | direction, approaching |
| 7 | 60 | AWAY | return, retreating |
| 7 | 61 | THROUGH | passthrough, traversal |
| 7 | 62 | AROUND | iteration, surrounding |
| 7 | 63 | BACK | backtrack, reverse |

> Byte 39 is a reserved hole in the grid. Extensions begin at byte 64.

## Uses in the Wild

The concept-byte grid is used identically across:

- **Light Code programs** — byte values are opcodes
- **LightNet mesh packets** — byte values are wire tokens
- **GlyphShrink prompt compression** — byte values replace word tokens
- **Lumina Hive attack classification** — byte values label threat concepts
- **Baby AI FACT table** — byte values are memory address keys

This is not a coincidence. It is the design. One semantic address space, used everywhere.

## Specification

See [SPEC.md](SPEC.md) for the full formal specification.

## Compatibility

See [COMPATIBILITY.md](COMPATIBILITY.md) for how to make any project concept-byte compatible.

## License

[MIT](LICENSE)
