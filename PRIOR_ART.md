# Prior Art Disclosure — Concept Bytes

**Inventor:** Zac Page (Vertexpace)
**First public disclosure:** June 2026 (this repository, git commit history)
**Status:** Public technical disclosure establishing prior art.

This document is a defensive publication. It places the following inventions
into the public record so that the techniques described here cannot be validly
patented by any other party after this date. The git commit history of this
repository provides a cryptographically timestamped record of first disclosure.

---

## Invention 1 — Concept-as-Address: a unified semantic byte space

A method in which a fixed vocabulary of N semantic concepts (here N = 64, on an
8×8 grid) is assigned single-byte integer identifiers (0–63), and that same
byte identifier serves simultaneously and without transformation as:

1. **An executable instruction opcode** — the byte IS the operation a virtual
   machine executes; there is no separate compilation from "concept name" to
   "opcode value."
2. **A memory address / semantic key** — agent memory is stored and retrieved
   by concept byte, making memory human-readable and machine-indexable at once.
3. **A wire-format token** — inter-process and inter-device messages are
   sequences of concept bytes, so code and communication share one alphabet.
4. **A compression token** — text is compressed by mapping terms to their
   concept bytes, with the compressed stream remaining directly executable.

**Novel aspect:** In all prior computer architectures (x86, ARM, RISC-V) the
instruction set, the semantic/addressing layer, and any compression codec are
distinct concerns handled by distinct layers. This invention unifies them into
a single integer-indexed table where one byte is opcode, address, message, and
compression token simultaneously.

## Invention 2 — Semantic distance routing

A method for routing a query or message to the most relevant handler by
computing the numeric distance between the query's concept byte and each
handler's domain concept byte on the fixed grid, selecting the handler of
minimum distance. Because the concept space is a fixed, shared, geometric
layout, semantic relevance is computable as simple integer arithmetic with no
model, embedding, or lookup service.

## Invention 3 — Graceful interoperability via reserved-byte pass-through

A protocol requirement in which any system implementing the concept-byte
standard MUST pass through unrecognised byte values rather than rejecting them,
identified by a magic prefix byte (0xCB). This permits forward-compatible
extension of the vocabulary above the frozen core (bytes 0–63) without breaking
existing implementations.

---

## Reference Implementations (in this repository)

- `sdk/python/` — Python reference implementation
- `sdk/rust/` — Rust reference implementation
- `sdk/js/` — JavaScript reference implementation
- `SPEC.md` — the formal v0.1.0 specification

All published under the MIT License, openly and without restriction, on the
date recorded in this repository's git history.

---

*This disclosure is made to protect these inventions by placing them in the
public domain as prior art. Vertexpace asserts authorship and first disclosure.*
