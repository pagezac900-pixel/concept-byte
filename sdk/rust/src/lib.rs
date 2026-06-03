//! concept-byte: A 64-entry semantic address space for AI agents.
//!
//! One byte. One concept. Human-readable. Machine-executable.
//!
//! The same byte that means `CAUSE` in a program means `CAUSE` in a memory
//! entry, a mesh packet, and a compression token.
//!
//! # Quick Start
//!
//! ```rust
//! use concept_byte::{encode, decode, distance, is_compatible};
//!
//! let seq = encode("CAUSE EXIST BECOME");
//! assert_eq!(seq, vec![0xCB, 0x08, 0x00, 0x10]);
//!
//! let text = decode(&seq);
//! assert_eq!(text, "CAUSE EXIST BECOME");
//!
//! assert_eq!(distance(8, 9), 1); // CAUSE vs PART_OF
//! assert!(is_compatible(&seq));
//! ```
//!
//! See the [specification](https://github.com/vertexpace/concept-byte-spec/blob/main/SPEC.md)
//! for the full canonical table and wire format.

/// Magic prefix byte that identifies a concept-byte binary sequence (0xCB = 203).
pub const MAGIC: u8 = 0xCB;

/// All 64 canonical concepts as `(byte_value, name)` pairs.
///
/// Sourced from concepts.rs in the NovaGlyph/kit/compiler.
/// Byte values 0–63 are frozen at v0.1.0. Byte 39 is a reserved hole.
pub const CONCEPTS: [(u8, &str); 63] = [
    // Row 0 — Absolutes (0–7)
    (0,  "EXIST"),
    (1,  "NOT_EXIST"),
    (2,  "SAME"),
    (3,  "DIFFERENT"),
    (4,  "TRUE"),
    (5,  "FALSE"),
    (6,  "NULL"),
    (7,  "UNKNOWN"),
    // Row 1 — Basic Relations (8–15)
    (8,  "CAUSE"),
    (9,  "PART_OF"),
    (10, "CONNECTED"),
    (11, "OPPOSITE"),
    (12, "ENABLE"),
    (13, "PREVENT"),
    (14, "REQUIRE"),
    (15, "DEPENDS_ON"),
    // Row 2 — Change (16–23)
    (16, "BECOME"),
    (17, "INCREASE"),
    (18, "DECREASE"),
    (19, "STAY"),
    (20, "REPLACES"),
    (21, "SUPPORTS"),
    (22, "CONFLICTS"),
    (23, "SIMILAR"),
    // Row 3 — Position/Temporal (24–31)
    (24, "BEFORE"),
    (25, "AFTER"),
    (26, "NOW"),
    (27, "HERE"),
    (28, "THERE"),
    (29, "DURING"),
    (30, "START"),
    (31, "END"),
    // Row 4 — Quantity (32–38, hole at 39)
    (32, "ONE"),
    (33, "MANY"),
    (34, "ALL"),
    (35, "NONE"),
    (36, "MORE"),
    (37, "LESS"),
    (38, "CYCLE"),
    // Row 5 — AI-Specific (40–47)
    (40, "INTENT"),
    (41, "ENTITY"),
    (42, "STATE"),
    (43, "GOAL"),
    (44, "RELATION"),
    (45, "CHANGE"),
    (46, "CONFIDENCE"),
    (47, "PRIORITY"),
    // Row 6 — Extended Relations (48–55)
    (48, "CONTAINS"),
    (49, "TYPE_OF"),
    (50, "INSTANCE_OF"),
    (51, "NEAR"),
    (52, "FAR"),
    (53, "ABOVE"),
    (54, "BELOW"),
    (55, "CENTER"),
    // Row 7 — Spatial-Temporal (56–63)
    (56, "EDGE"),
    (57, "INSIDE"),
    (58, "OUTSIDE"),
    (59, "TOWARD"),
    (60, "AWAY"),
    (61, "THROUGH"),
    (62, "AROUND"),
    (63, "BACK"),
];

/// Look up the byte value for a concept name.
///
/// Returns `None` if the name is not in the canonical table.
///
/// # Examples
///
/// ```rust
/// use concept_byte::byte_for_name;
/// assert_eq!(byte_for_name("CAUSE"), Some(8));
/// assert_eq!(byte_for_name("foobar"), None);
/// ```
pub fn byte_for_name(name: &str) -> Option<u8> {
    CONCEPTS.iter().find(|(_, n)| *n == name).map(|(b, _)| *b)
}

/// Look up the name for a concept byte value.
///
/// Returns `None` for byte 39 (reserved hole) and any byte > 63.
///
/// # Examples
///
/// ```rust
/// use concept_byte::name_for_byte;
/// assert_eq!(name_for_byte(8), Some("CAUSE"));
/// assert_eq!(name_for_byte(39), None); // reserved hole
/// ```
pub fn name_for_byte(byte: u8) -> Option<&'static str> {
    CONCEPTS.iter().find(|(b, _)| *b == byte).map(|(_, n)| *n)
}

/// Encode a space-separated sequence of concept names into bytes.
///
/// Prepends the magic byte `0xCB`. Unknown concept names are silently
/// skipped (use [`encode_strict`] to error on unknowns).
///
/// # Examples
///
/// ```rust
/// use concept_byte::encode;
/// assert_eq!(encode("CAUSE EXIST BECOME"), vec![0xCB, 0x08, 0x00, 0x10]);
/// assert_eq!(encode(""), vec![0xCB]);
/// ```
pub fn encode(text: &str) -> Vec<u8> {
    let mut out = vec![MAGIC];
    for token in text.split_whitespace() {
        if let Some(b) = byte_for_name(token) {
            out.push(b);
        }
    }
    out
}

/// Encode strictly: returns `Err` with the first unknown concept name.
///
/// # Examples
///
/// ```rust
/// use concept_byte::encode_strict;
/// assert!(encode_strict("CAUSE EXIST").is_ok());
/// assert!(encode_strict("CAUSE FOOBAR").is_err());
/// ```
pub fn encode_strict(text: &str) -> Result<Vec<u8>, String> {
    let mut out = vec![MAGIC];
    for token in text.split_whitespace() {
        match byte_for_name(token) {
            Some(b) => out.push(b),
            None => return Err(format!("Unknown concept: {token:?}")),
        }
    }
    Ok(out)
}

/// Decode a concept-byte sequence back to a space-separated name string.
///
/// Strips the magic prefix `0xCB` if present. Unknown bytes are represented
/// as `?XX` (hex) to satisfy the spec's pass-through requirement.
///
/// # Examples
///
/// ```rust
/// use concept_byte::decode;
/// assert_eq!(decode(&[0xCB, 0x08, 0x00, 0x10]), "CAUSE EXIST BECOME");
/// assert_eq!(decode(&[0xCB]), "");
/// // Unknown byte is passed through as ?XX
/// let result = decode(&[0xCB, 0x08, 0xFF]);
/// assert!(result.contains("CAUSE"));
/// assert!(result.contains("?ff"));
/// ```
pub fn decode(data: &[u8]) -> String {
    let payload = if data.first() == Some(&MAGIC) {
        &data[1..]
    } else {
        data
    };

    let names: Vec<String> = payload
        .iter()
        .map(|&b| {
            name_for_byte(b)
                .map(|s| s.to_string())
                .unwrap_or_else(|| format!("?{b:02x}"))
        })
        .collect();

    names.join(" ")
}

/// Return the semantic distance between two concept byte values.
///
/// Defined as `|a - b|`. Concepts in the same row of the 8×8 grid
/// (within 7 bytes of each other) share semantic neighbourhood.
///
/// # Examples
///
/// ```rust
/// use concept_byte::distance;
/// assert_eq!(distance(8, 9), 1);   // CAUSE vs PART_OF
/// assert_eq!(distance(9, 8), 1);   // symmetric
/// assert_eq!(distance(0, 63), 63); // EXIST vs BACK
/// ```
pub fn distance(a: u8, b: u8) -> u8 {
    a.abs_diff(b)
}

/// Return `true` if `data` begins with the concept-byte magic prefix `0xCB`.
///
/// # Examples
///
/// ```rust
/// use concept_byte::{is_compatible, encode};
/// assert!(is_compatible(&encode("CAUSE")));
/// assert!(!is_compatible(b"hello"));
/// assert!(!is_compatible(&[]));
/// ```
pub fn is_compatible(data: &[u8]) -> bool {
    data.first() == Some(&MAGIC)
}

// ---------------------------------------------------------------------------
// Tests
// ---------------------------------------------------------------------------

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_concepts_count() {
        assert_eq!(CONCEPTS.len(), 63); // 64-slot grid minus reserved hole at byte 39;
    }

    #[test]
    fn test_magic_byte() {
        assert_eq!(MAGIC, 0xCB);
    }

    #[test]
    fn test_byte_for_name_known() {
        assert_eq!(byte_for_name("CAUSE"), Some(8));
        assert_eq!(byte_for_name("EXIST"), Some(0));
        assert_eq!(byte_for_name("BACK"), Some(63));
    }

    #[test]
    fn test_byte_for_name_unknown() {
        assert_eq!(byte_for_name("FOOBAR"), None);
        assert_eq!(byte_for_name("cause"), None); // case-sensitive
    }

    #[test]
    fn test_name_for_byte_known() {
        assert_eq!(name_for_byte(8), Some("CAUSE"));
        assert_eq!(name_for_byte(0), Some("EXIST"));
        assert_eq!(name_for_byte(63), Some("BACK"));
    }

    #[test]
    fn test_name_for_byte_hole() {
        assert_eq!(name_for_byte(39), None); // reserved hole
    }

    #[test]
    fn test_encode_basic() {
        assert_eq!(encode("CAUSE EXIST BECOME"), vec![0xCB, 0x08, 0x00, 0x10]);
    }

    #[test]
    fn test_encode_empty() {
        assert_eq!(encode(""), vec![0xCB]);
    }

    #[test]
    fn test_encode_single() {
        let result = encode("GOAL");
        assert_eq!(result, vec![0xCB, 43]);
    }

    #[test]
    fn test_encode_strict_ok() {
        assert!(encode_strict("CAUSE EXIST").is_ok());
    }

    #[test]
    fn test_encode_strict_unknown() {
        let err = encode_strict("CAUSE FOOBAR");
        assert!(err.is_err());
        assert!(err.unwrap_err().contains("FOOBAR"));
    }

    #[test]
    fn test_decode_with_magic() {
        assert_eq!(decode(&[0xCB, 0x08, 0x00, 0x10]), "CAUSE EXIST BECOME");
    }

    #[test]
    fn test_decode_without_magic() {
        assert_eq!(decode(&[0x08, 0x00]), "CAUSE EXIST");
    }

    #[test]
    fn test_decode_empty_magic_only() {
        assert_eq!(decode(&[0xCB]), "");
    }

    #[test]
    fn test_decode_unknown_passthrough() {
        let result = decode(&[0xCB, 0x08, 0xFF]);
        assert!(result.contains("CAUSE"));
        assert!(result.contains("?ff"));
    }

    #[test]
    fn test_roundtrip() {
        let original = "INTENT CAUSE ENTITY GOAL BECOME END";
        assert_eq!(decode(&encode(original)), original);
    }

    #[test]
    fn test_distance_same() {
        assert_eq!(distance(8, 8), 0);
    }

    #[test]
    fn test_distance_adjacent() {
        assert_eq!(distance(8, 9), 1);
    }

    #[test]
    fn test_distance_symmetric() {
        assert_eq!(distance(10, 40), distance(40, 10));
    }

    #[test]
    fn test_distance_max() {
        assert_eq!(distance(0, 63), 63);
    }

    #[test]
    fn test_is_compatible_true() {
        assert!(is_compatible(&encode("CAUSE")));
        assert!(is_compatible(&[0xCB]));
    }

    #[test]
    fn test_is_compatible_false() {
        assert!(!is_compatible(b"hello"));
        assert!(!is_compatible(&[]));
    }

    #[test]
    fn test_no_duplicate_bytes() {
        let mut seen = std::collections::HashSet::new();
        for (b, _) in &CONCEPTS {
            assert!(seen.insert(b), "Duplicate byte value: {b}");
        }
    }

    #[test]
    fn test_no_duplicate_names() {
        let mut seen = std::collections::HashSet::new();
        for (_, name) in &CONCEPTS {
            assert!(seen.insert(*name), "Duplicate name: {name}");
        }
    }

    #[test]
    fn test_all_base_bytes_in_range() {
        for (b, _) in &CONCEPTS {
            assert!(*b <= 63, "Byte {b} is out of 0–63 base range");
        }
    }
}
