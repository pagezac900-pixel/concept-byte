"""
concept-byte: A 64-entry semantic address space for AI agents.

One byte. One concept. Human-readable. Machine-executable.

Spec: https://github.com/vertexpace/concept-byte-spec
"""

from __future__ import annotations

__version__ = "0.1.0"
__all__ = [
    "CONCEPTS",
    "MAGIC",
    "encode",
    "decode",
    "distance",
    "is_compatible",
    "ConceptByteError",
    "UnknownConceptError",
]

# Magic prefix byte that identifies a concept-byte binary sequence.
MAGIC: int = 0xCB  # 203

# ---------------------------------------------------------------------------
# Canonical concept table — sourced from concepts.rs (NovaGlyph/kit/compiler)
# Byte values are frozen at v0.1.0 and will not change.
# ---------------------------------------------------------------------------

# Maps concept name (str) -> byte value (int)
# Maps byte value (int) -> concept name (str)
# Both directions are stored in the same dict for O(1) lookup in both
# directions.  Integer keys and string keys cannot collide because str != int.
CONCEPTS: dict[str | int, str | int] = {
    # --- Row 0: Absolutes (0–7) ---
    "EXIST":        0,   0:  "EXIST",
    "NOT_EXIST":    1,   1:  "NOT_EXIST",
    "SAME":         2,   2:  "SAME",
    "DIFFERENT":    3,   3:  "DIFFERENT",
    "TRUE":         4,   4:  "TRUE",
    "FALSE":        5,   5:  "FALSE",
    "NULL":         6,   6:  "NULL",
    "UNKNOWN":      7,   7:  "UNKNOWN",
    # --- Row 1: Basic Relations (8–15) ---
    "CAUSE":        8,   8:  "CAUSE",
    "PART_OF":      9,   9:  "PART_OF",
    "CONNECTED":   10,  10:  "CONNECTED",
    "OPPOSITE":    11,  11:  "OPPOSITE",
    "ENABLE":      12,  12:  "ENABLE",
    "PREVENT":     13,  13:  "PREVENT",
    "REQUIRE":     14,  14:  "REQUIRE",
    "DEPENDS_ON":  15,  15:  "DEPENDS_ON",
    # --- Row 2: Change (16–23) ---
    "BECOME":      16,  16:  "BECOME",
    "INCREASE":    17,  17:  "INCREASE",
    "DECREASE":    18,  18:  "DECREASE",
    "STAY":        19,  19:  "STAY",
    "REPLACES":    20,  20:  "REPLACES",
    "SUPPORTS":    21,  21:  "SUPPORTS",
    "CONFLICTS":   22,  22:  "CONFLICTS",
    "SIMILAR":     23,  23:  "SIMILAR",
    # --- Row 3: Position/Temporal (24–31) ---
    "BEFORE":      24,  24:  "BEFORE",
    "AFTER":       25,  25:  "AFTER",
    "NOW":         26,  26:  "NOW",
    "HERE":        27,  27:  "HERE",
    "THERE":       28,  28:  "THERE",
    "DURING":      29,  29:  "DURING",
    "START":       30,  30:  "START",
    "END":         31,  31:  "END",
    # --- Row 4: Quantity (32–39) ---
    "ONE":         32,  32:  "ONE",
    "MANY":        33,  33:  "MANY",
    "ALL":         34,  34:  "ALL",
    "NONE":        35,  35:  "NONE",
    "MORE":        36,  36:  "MORE",
    "LESS":        37,  37:  "LESS",
    "CYCLE":       38,  38:  "CYCLE",
    # byte 39 is a reserved hole — no entry
    # --- Row 5: AI-Specific (40–47) ---
    "INTENT":      40,  40:  "INTENT",
    "ENTITY":      41,  41:  "ENTITY",
    "STATE":       42,  42:  "STATE",
    "GOAL":        43,  43:  "GOAL",
    "RELATION":    44,  44:  "RELATION",
    "CHANGE":      45,  45:  "CHANGE",
    "CONFIDENCE":  46,  46:  "CONFIDENCE",
    "PRIORITY":    47,  47:  "PRIORITY",
    # --- Row 6: Extended Relations (48–55) ---
    "CONTAINS":    48,  48:  "CONTAINS",
    "TYPE_OF":     49,  49:  "TYPE_OF",
    "INSTANCE_OF": 50,  50:  "INSTANCE_OF",
    "NEAR":        51,  51:  "NEAR",
    "FAR":         52,  52:  "FAR",
    "ABOVE":       53,  53:  "ABOVE",
    "BELOW":       54,  54:  "BELOW",
    "CENTER":      55,  55:  "CENTER",
    # --- Row 7: Spatial-Temporal (56–63) ---
    "EDGE":        56,  56:  "EDGE",
    "INSIDE":      57,  57:  "INSIDE",
    "OUTSIDE":     58,  58:  "OUTSIDE",
    "TOWARD":      59,  59:  "TOWARD",
    "AWAY":        60,  60:  "AWAY",
    "THROUGH":     61,  61:  "THROUGH",
    "AROUND":      62,  62:  "AROUND",
    "BACK":        63,  63:  "BACK",
}


# ---------------------------------------------------------------------------
# Exceptions
# ---------------------------------------------------------------------------

class ConceptByteError(Exception):
    """Base exception for concept-byte errors."""


class UnknownConceptError(ConceptByteError):
    """Raised when a concept name is not in the canonical table."""

    def __init__(self, name: str) -> None:
        super().__init__(
            f"Unknown concept: {name!r}. "
            "See CONCEPTS for the 64 canonical names."
        )
        self.name = name


# ---------------------------------------------------------------------------
# Core API
# ---------------------------------------------------------------------------

def encode(text: str) -> bytes:
    """Encode a space-separated sequence of concept names to bytes.

    Prepends the magic byte ``0xCB`` to the result.

    Parameters
    ----------
    text:
        A space-separated string of canonical concept names, e.g.
        ``"CAUSE EXIST BECOME"``.

    Returns
    -------
    bytes
        ``b'\\xcb'`` followed by one byte per concept.

    Raises
    ------
    UnknownConceptError
        If any token in *text* is not a recognised concept name.

    Examples
    --------
    >>> encode("CAUSE EXIST BECOME")
    b'\\xcb\\x08\\x00\\x10'
    """
    tokens = text.strip().split()
    payload = bytearray()
    for token in tokens:
        if token not in CONCEPTS:
            raise UnknownConceptError(token)
        payload.append(CONCEPTS[token])  # type: ignore[arg-type]
    return bytes([MAGIC]) + bytes(payload)


def decode(data: bytes) -> str:
    """Decode a concept-byte sequence back to a space-separated name string.

    The magic prefix ``0xCB`` is stripped if present.  Unknown bytes are
    represented as ``?<hex>`` (e.g. ``?27``) to satisfy the pass-through
    requirement of the spec.

    Parameters
    ----------
    data:
        Raw bytes, optionally prefixed with ``0xCB``.

    Returns
    -------
    str
        Space-separated canonical concept names.

    Examples
    --------
    >>> decode(b'\\xcb\\x08\\x00\\x10')
    'CAUSE EXIST BECOME'
    """
    payload = data[1:] if data and data[0] == MAGIC else data
    names = []
    for byte in payload:
        if byte in CONCEPTS:
            names.append(CONCEPTS[byte])  # type: ignore[index]
        else:
            names.append(f"?{byte:02x}")
    return " ".join(names)


def distance(a: int, b: int) -> int:
    """Return the semantic distance between two concept byte values.

    Distance is defined as ``|a - b|``.  Concepts in the same row of
    the 8×8 grid (i.e. within 7 of each other) share semantic neighbourhood.

    Parameters
    ----------
    a, b:
        Byte values of two concepts (0–63).

    Returns
    -------
    int
        Non-negative integer distance.

    Examples
    --------
    >>> distance(8, 9)   # CAUSE vs PART_OF
    1
    >>> distance(0, 63)  # EXIST vs BACK
    63
    """
    return abs(a - b)


def is_compatible(data: bytes) -> bool:
    """Return True if *data* begins with the concept-byte magic prefix ``0xCB``.

    Parameters
    ----------
    data:
        Any bytes object.

    Returns
    -------
    bool

    Examples
    --------
    >>> is_compatible(b'\\xcb\\x08')
    True
    >>> is_compatible(b'hello')
    False
    """
    return len(data) >= 1 and data[0] == MAGIC
