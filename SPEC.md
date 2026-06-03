# concept-byte Specification

**Version:** 0.1.0  
**Status:** Draft  
**Date:** 2026-06-03

---

## 1. Overview

concept-byte is a semantic address space: a mapping from 64 canonical English concept names to fixed single-byte values (0–63). The mapping is permanent. Any software system that reads and writes concept-byte sequences is interoperable with any other, without a shared schema, without a model, and without coordination at runtime.

The core claim: the concepts required to describe computation, memory, relation, and intent are finite and small. Sixty-four is enough for a base vocabulary. Extensions are supported above byte 63, but the base 64 bytes are frozen as of v0.1.0 and will not change.

---

## 2. The 64 Canonical Concepts

Byte 39 is a reserved hole. All other values 0–38 and 40–63 are assigned.

### Row 0 — Absolutes (bytes 0–7)

| Byte | Dec | Name | Semantic Meaning |
|------|-----|------|-----------------|
| 0x00 | 0 | `EXIST` | Declaration of presence; let/var; something exists |
| 0x01 | 1 | `NOT_EXIST` | Negation of presence; free/delete/drop |
| 0x02 | 2 | `SAME` | Equality, identity; == |
| 0x03 | 3 | `DIFFERENT` | Inequality, distinction; != |
| 0x04 | 4 | `TRUE` | Boolean true literal |
| 0x05 | 5 | `FALSE` | Boolean false literal |
| 0x06 | 6 | `NULL` | Null/none/empty; absence of value |
| 0x07 | 7 | `UNKNOWN` | Unknown or indeterminate state; ? |

### Row 1 — Basic Relations (bytes 8–15)

| Byte | Dec | Name | Semantic Meaning |
|------|-----|------|-----------------|
| 0x08 | 8 | `CAUSE` | Conditional trigger; if |
| 0x09 | 9 | `PART_OF` | Field access, membership; `.` |
| 0x0A | 10 | `CONNECTED` | Pipe, arrow, link; `->` |
| 0x0B | 11 | `OPPOSITE` | Logical not, negation; `!` |
| 0x0C | 12 | `ENABLE` | Function definition; fn |
| 0x0D | 13 | `PREVENT` | Block, deny, guard |
| 0x0E | 14 | `REQUIRE` | Import, use, dependency |
| 0x0F | 15 | `DEPENDS_ON` | Type annotation, precondition; `:` |

### Row 2 — Change (bytes 16–23)

| Byte | Dec | Name | Semantic Meaning |
|------|-----|------|-----------------|
| 0x10 | 16 | `BECOME` | Assignment; `=` |
| 0x11 | 17 | `INCREASE` | Increment, add; `+=` |
| 0x12 | 18 | `DECREASE` | Decrement, subtract; `-=` |
| 0x13 | 19 | `STAY` | Const, immutable, unchanged |
| 0x14 | 20 | `REPLACES` | Mutable reassignment |
| 0x15 | 21 | `SUPPORTS` | Implements, extends |
| 0x16 | 22 | `CONFLICTS` | Error, throw, contradiction |
| 0x17 | 23 | `SIMILAR` | Approximate match; `~` |

### Row 3 — Position / Temporal (bytes 24–31)

| Byte | Dec | Name | Semantic Meaning |
|------|-----|------|-----------------|
| 0x18 | 24 | `BEFORE` | Sequencing; precedes |
| 0x19 | 25 | `AFTER` | Sequencing; follows |
| 0x1A | 26 | `NOW` | Async; current moment |
| 0x1B | 27 | `HERE` | Self, this |
| 0x1C | 28 | `THERE` | Reference, remote target |
| 0x1D | 29 | `DURING` | While, concurrent |
| 0x1E | 30 | `START` | Block open, begin; `{` |
| 0x1F | 31 | `END` | Block close, terminate; `}` |

### Row 4 — Quantity (bytes 32–39)

| Byte | Dec | Name | Semantic Meaning |
|------|-----|------|-----------------|
| 0x20 | 32 | `ONE` | Singular; numeric 1 |
| 0x21 | 33 | `MANY` | Array, list, plural; `[]` |
| 0x22 | 34 | `ALL` | Wildcard, spread, every; `*` |
| 0x23 | 35 | `NONE` | Empty, no items; `Option::None` |
| 0x24 | 36 | `MORE` | Greater than; `>` |
| 0x25 | 37 | `LESS` | Less than; `<` |
| 0x26 | 38 | `CYCLE` | For, loop, iteration |
| 0x27 | 39 | *(reserved)* | Reserved hole — must be passed through, not interpreted |

### Row 5 — AI-Specific (bytes 40–47)

| Byte | Dec | Name | Semantic Meaning |
|------|-----|------|-----------------|
| 0x28 | 40 | `INTENT` | AI intent marker; declared purpose |
| 0x29 | 41 | `ENTITY` | Struct, record, named thing |
| 0x2A | 42 | `STATE` | Enum, state machine, current mode |
| 0x2B | 43 | `GOAL` | AI goal marker; desired outcome |
| 0x2C | 44 | `RELATION` | Link between entities |
| 0x2D | 45 | `CHANGE` | State transition |
| 0x2E | 46 | `CONFIDENCE` | Certainty level |
| 0x2F | 47 | `PRIORITY` | Urgency marker |

### Row 6 — Extended Relations (bytes 48–55)

| Byte | Dec | Name | Semantic Meaning |
|------|-----|------|-----------------|
| 0x30 | 48 | `CONTAINS` | Membership test; `in` |
| 0x31 | 49 | `TYPE_OF` | Type keyword; category |
| 0x32 | 50 | `INSTANCE_OF` | Runtime type check |
| 0x33 | 51 | `NEAR` | Proximity; close |
| 0x34 | 52 | `FAR` | Remote, distant |
| 0x35 | 53 | `ABOVE` | Hierarchy parent |
| 0x36 | 54 | `BELOW` | Hierarchy child |
| 0x37 | 55 | `CENTER` | Central, focal point |

### Row 7 — Spatial-Temporal (bytes 56–63)

| Byte | Dec | Name | Semantic Meaning |
|------|-----|------|-----------------|
| 0x38 | 56 | `EDGE` | Mesh edge, boundary |
| 0x39 | 57 | `INSIDE` | Scope, interior |
| 0x3A | 58 | `OUTSIDE` | Pub, export, public |
| 0x3B | 59 | `TOWARD` | Direction, approaching |
| 0x3C | 60 | `AWAY` | Return, retreating |
| 0x3D | 61 | `THROUGH` | Passthrough, traversal |
| 0x3E | 62 | `AROUND` | Iteration, surrounding |
| 0x3F | 63 | `BACK` | Backtrack, reverse |

---

## 3. Wire Format

A concept-byte sequence transmitted over a network or stored as a binary blob MUST begin with the magic byte `0xCB` (decimal 203).

```
+--------+--------+--------+--------+- - -+
| 0xCB   | byte_0 | byte_1 | byte_2 | ... |
+--------+--------+--------+--------+- - -+
```

- **Magic byte:** `0xCB` (1 byte). Identifies the payload as a concept-byte sequence.
- **Payload:** Zero or more concept bytes. No length prefix is mandated by this spec; framing is the responsibility of the transport layer.
- **Minimum valid sequence:** `0xCB` alone (empty sequence) is valid.

### 3.1 Magic Byte Rationale

`0xCB` = 203 decimal. It does not appear in valid UTF-8 as a single-byte code point and is not a valid ASCII character, so it is safe to use as a sentinel in mixed text/binary streams. The mnemonic is: **C**oncept **B**yte.

---

## 4. Encoding Rules

### 4.1 Source encoding (text)

In source code and human-readable formats, concepts are written as their uppercase canonical names:

```
CAUSE EXIST BECOME END
```

Names containing underscores (`PART_OF`, `TYPE_OF`, `NOT_EXIST`, etc.) MUST be written with underscores, not spaces, when used as tokens.

Canonical names are case-sensitive. `cause` and `Cause` are not valid concept names; `CAUSE` is.

### 4.2 Binary encoding

Each concept is encoded as a single unsigned 8-bit integer (`u8`). The byte value is the decimal value in the table above.

Multi-concept sequences are a flat byte array with no separator between concepts. Framing is provided by the `0xCB` magic prefix when the sequence is transmitted as a self-describing blob.

### 4.3 Unknown bytes in a sequence

Implementations MUST pass through any byte value they do not recognise, rather than rejecting the sequence. This preserves forward compatibility: a v0.1 implementation receiving a sequence that contains v0.2 extension bytes must still decode the bytes it understands and preserve the unknown bytes in the output.

---

## 5. Memory Format

A concept-byte memory entry is a key-value record where the key is a concept-byte sequence and the value is arbitrary data (text, binary, or another concept-byte sequence).

```
key:   [0xCB] [concept...]+    # magic + one or more concept bytes
value: <arbitrary bytes>
```

### 5.1 Semantic retrieval

Because concept bytes are numeric, semantic distance between two entries is computable without an embedding model:

```
distance(a, b) = |byte(a) - byte(b)|
```

Concepts with nearby byte values belong to the same row of the 8×8 grid and share semantic neighbourhood. This enables nearest-neighbour retrieval on raw byte arithmetic — no vector index required.

### 5.2 Memory entry serialisation

When persisting a memory store, entries SHOULD be serialised as newline-delimited records:

```
<hex key>\t<base64 value>\n
```

Example:
```
cb0800\tdGhlIHVzZXIgbG9nZ2VkIGlu
```

---

## 6. Versioning

- **Bytes 0–63** are frozen as of v0.1.0. They will not be reassigned or removed in any future version of this specification.
- **Byte 39** is a reserved hole. It MUST be passed through gracefully but carries no defined meaning.
- **Bytes 64–202** are reserved for future standard extensions. Implementors MUST NOT assign private meanings to these bytes; doing so will conflict with future versions of this spec.
- **Bytes 203** (`0xCB`) is the magic prefix and MUST NOT appear as a concept byte in a payload.
- **Bytes 204–255** are available for private/experimental extensions. Implementations using private extensions MUST NOT claim concept-byte compatibility unless they also support all 64 core bytes.

### 6.1 Version negotiation

When two systems exchange concept-byte sequences they MAY include a version header before the magic byte. The format of such headers is outside the scope of this specification and is left to the transport layer.

---

## 7. Interoperability Requirements

A system is concept-byte compatible if and only if:

1. It correctly maps all 64 canonical concept names to their assigned byte values.
2. It emits the `0xCB` magic prefix on binary concept-byte sequences.
3. It passes through unknown bytes without error.
4. It does not assign private meanings to bytes 64–202.

Partial implementations (supporting a subset of the 64 concepts) are NOT concept-byte compatible. A compatible implementation must support the full base table.

---

## 8. Code Examples

### Encoding a conditional statement

```python
# "If something exists, change it"
from concept_byte import encode
seq = encode("CAUSE EXIST BECOME")
# => b'\xcb\x08\x00\x10'
```

### Storing a memory entry

```python
from concept_byte import encode

# Tag a memory entry with the concept sequence GOAL + ENTITY
key = encode("GOAL ENTITY")        # => b'\xcb\x2b\x29'
value = b"user wants to create a new project"
memory_store[key] = value
```

### Semantic retrieval

```python
from concept_byte import distance, CONCEPTS

query_byte = CONCEPTS["GOAL"]      # => 43
candidates = memory_store.keys()

# Find the closest concept key
best = min(candidates, key=lambda k: distance(k[1], query_byte))
```

### Wire packet (LightNet-style)

```
[0xCB] [INTENT=0x28] [CAUSE=0x08] [CONNECTED=0x0A] [ENTITY=0x29]
```

Meaning: "an intent that causes a connection to an entity" — interpretable by any concept-byte implementation without a schema.

---

## 9. Reference Implementations

| Language | Location | Notes |
|----------|----------|-------|
| Python | `sdk/python/` | `pip install concept-byte` |
| Rust | `sdk/rust/` | `cargo add concept-byte` |
| JavaScript | `sdk/js/` | `npm install concept-byte`, ESM + CJS |

---

## 10. Changelog

| Version | Date | Notes |
|---------|------|-------|
| 0.1.0 | 2026-06-03 | Initial release. 64 concepts frozen. |
