/**
 * concept-byte: A 64-entry semantic address space for AI agents.
 *
 * One byte. One concept. Human-readable. Machine-executable.
 *
 * Works in browsers (ESM) and Node.js (ESM + CJS via package.json exports).
 *
 * @module concept-byte
 * @version 0.1.0
 * @see https://github.com/vertexpace/concept-byte-spec/blob/main/SPEC.md
 */

'use strict';

/**
 * Magic prefix byte that identifies a concept-byte binary sequence.
 * Value: 0xCB (203)
 */
export const MAGIC = 0xCB;

/**
 * All 64 canonical concepts.
 *
 * CONCEPTS["CAUSE"]  => 8   (name → byte)
 * CONCEPTS[8]        => "CAUSE"  (byte → name)
 *
 * Byte 39 is a reserved hole and has no entry.
 * Sourced from concepts.rs (NovaGlyph/kit/compiler). Values frozen at v0.1.0.
 *
 * @type {Object.<string|number, number|string>}
 */
export const CONCEPTS = Object.freeze({
  // Row 0 — Absolutes (0–7)
  "EXIST":        0,   0:  "EXIST",
  "NOT_EXIST":    1,   1:  "NOT_EXIST",
  "SAME":         2,   2:  "SAME",
  "DIFFERENT":    3,   3:  "DIFFERENT",
  "TRUE":         4,   4:  "TRUE",
  "FALSE":        5,   5:  "FALSE",
  "NULL":         6,   6:  "NULL",
  "UNKNOWN":      7,   7:  "UNKNOWN",
  // Row 1 — Basic Relations (8–15)
  "CAUSE":        8,   8:  "CAUSE",
  "PART_OF":      9,   9:  "PART_OF",
  "CONNECTED":   10,  10:  "CONNECTED",
  "OPPOSITE":    11,  11:  "OPPOSITE",
  "ENABLE":      12,  12:  "ENABLE",
  "PREVENT":     13,  13:  "PREVENT",
  "REQUIRE":     14,  14:  "REQUIRE",
  "DEPENDS_ON":  15,  15:  "DEPENDS_ON",
  // Row 2 — Change (16–23)
  "BECOME":      16,  16:  "BECOME",
  "INCREASE":    17,  17:  "INCREASE",
  "DECREASE":    18,  18:  "DECREASE",
  "STAY":        19,  19:  "STAY",
  "REPLACES":    20,  20:  "REPLACES",
  "SUPPORTS":    21,  21:  "SUPPORTS",
  "CONFLICTS":   22,  22:  "CONFLICTS",
  "SIMILAR":     23,  23:  "SIMILAR",
  // Row 3 — Position/Temporal (24–31)
  "BEFORE":      24,  24:  "BEFORE",
  "AFTER":       25,  25:  "AFTER",
  "NOW":         26,  26:  "NOW",
  "HERE":        27,  27:  "HERE",
  "THERE":       28,  28:  "THERE",
  "DURING":      29,  29:  "DURING",
  "START":       30,  30:  "START",
  "END":         31,  31:  "END",
  // Row 4 — Quantity (32–38, hole at 39)
  "ONE":         32,  32:  "ONE",
  "MANY":        33,  33:  "MANY",
  "ALL":         34,  34:  "ALL",
  "NONE":        35,  35:  "NONE",
  "MORE":        36,  36:  "MORE",
  "LESS":        37,  37:  "LESS",
  "CYCLE":       38,  38:  "CYCLE",
  // byte 39 is a reserved hole — intentionally absent
  // Row 5 — AI-Specific (40–47)
  "INTENT":      40,  40:  "INTENT",
  "ENTITY":      41,  41:  "ENTITY",
  "STATE":       42,  42:  "STATE",
  "GOAL":        43,  43:  "GOAL",
  "RELATION":    44,  44:  "RELATION",
  "CHANGE":      45,  45:  "CHANGE",
  "CONFIDENCE":  46,  46:  "CONFIDENCE",
  "PRIORITY":    47,  47:  "PRIORITY",
  // Row 6 — Extended Relations (48–55)
  "CONTAINS":    48,  48:  "CONTAINS",
  "TYPE_OF":     49,  49:  "TYPE_OF",
  "INSTANCE_OF": 50,  50:  "INSTANCE_OF",
  "NEAR":        51,  51:  "NEAR",
  "FAR":         52,  52:  "FAR",
  "ABOVE":       53,  53:  "ABOVE",
  "BELOW":       54,  54:  "BELOW",
  "CENTER":      55,  55:  "CENTER",
  // Row 7 — Spatial-Temporal (56–63)
  "EDGE":        56,  56:  "EDGE",
  "INSIDE":      57,  57:  "INSIDE",
  "OUTSIDE":     58,  58:  "OUTSIDE",
  "TOWARD":      59,  59:  "TOWARD",
  "AWAY":        60,  60:  "AWAY",
  "THROUGH":     61,  61:  "THROUGH",
  "AROUND":      62,  62:  "AROUND",
  "BACK":        63,  63:  "BACK",
});

/**
 * Encode a space-separated sequence of concept names to a Uint8Array.
 *
 * Prepends the magic byte 0xCB. Unknown names throw a TypeError.
 *
 * @param {string} text - Space-separated concept names, e.g. "CAUSE EXIST BECOME"
 * @returns {Uint8Array} Magic-prefixed byte sequence
 * @throws {TypeError} If any token is not a recognised concept name
 *
 * @example
 * encode("CAUSE EXIST BECOME")
 * // => Uint8Array [0xCB, 0x08, 0x00, 0x10]
 */
export function encode(text) {
  const tokens = text.trim() === '' ? [] : text.trim().split(/\s+/);
  const payload = [];
  for (const token of tokens) {
    if (!(token in CONCEPTS)) {
      throw new TypeError(
        `Unknown concept: ${JSON.stringify(token)}. See CONCEPTS for the 64 canonical names.`
      );
    }
    payload.push(CONCEPTS[token]);
  }
  return new Uint8Array([MAGIC, ...payload]);
}

/**
 * Decode a concept-byte Uint8Array (or array of numbers) back to a
 * space-separated name string.
 *
 * Strips the magic prefix 0xCB if present. Unknown bytes are represented
 * as "?XX" (hex) to satisfy the spec's pass-through requirement.
 *
 * @param {Uint8Array|number[]} data - Raw bytes
 * @returns {string} Space-separated canonical concept names
 *
 * @example
 * decode(new Uint8Array([0xCB, 0x08, 0x00, 0x10]))
 * // => "CAUSE EXIST BECOME"
 */
export function decode(data) {
  const bytes = data instanceof Uint8Array ? data : new Uint8Array(data);
  const payload = bytes.length > 0 && bytes[0] === MAGIC ? bytes.slice(1) : bytes;
  const names = [];
  for (const byte of payload) {
    if (byte in CONCEPTS) {
      names.push(CONCEPTS[byte]);
    } else {
      names.push(`?${byte.toString(16).padStart(2, '0')}`);
    }
  }
  return names.join(' ');
}

/**
 * Return the semantic distance between two concept byte values.
 *
 * Defined as |a - b|. Concepts in the same row of the 8×8 grid
 * (within 7 bytes of each other) share semantic neighbourhood.
 *
 * @param {number} a - Byte value of the first concept
 * @param {number} b - Byte value of the second concept
 * @returns {number} Non-negative integer distance
 *
 * @example
 * distance(8, 9)   // => 1  (CAUSE vs PART_OF)
 * distance(0, 63)  // => 63 (EXIST vs BACK)
 */
export function distance(a, b) {
  return Math.abs(a - b);
}

/**
 * Return true if data begins with the concept-byte magic prefix 0xCB.
 *
 * @param {Uint8Array|number[]} data - Any bytes
 * @returns {boolean}
 *
 * @example
 * isCompatible(encode("CAUSE"))  // => true
 * isCompatible(new TextEncoder().encode("hello"))  // => false
 */
export function isCompatible(data) {
  const bytes = data instanceof Uint8Array ? data : new Uint8Array(data);
  return bytes.length >= 1 && bytes[0] === MAGIC;
}

// ---------------------------------------------------------------------------
// CJS interop shim — allows require('concept-byte') in Node.js when loaded
// via the "main" field in package.json pointing to cjs/index.cjs.
// This file is the ESM canonical source.
// ---------------------------------------------------------------------------
