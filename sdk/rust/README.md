# concept-byte (Rust)

Rust implementation of the concept-byte specification.

```toml
[dependencies]
concept-byte = "0.1.0"
```

```rust
use concept_byte::{encode, decode, distance, is_compatible};

let seq = encode("CAUSE EXIST BECOME");
assert_eq!(seq, vec![0xCB, 0x08, 0x00, 0x10]);

let text = decode(&seq);
assert_eq!(text, "CAUSE EXIST BECOME");

assert_eq!(distance(8, 9), 1); // CAUSE vs PART_OF — same row
assert!(is_compatible(&seq));
```

See the [full specification](../../SPEC.md).
