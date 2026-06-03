/**
 * concept-byte JavaScript SDK tests
 * Run with: node --test tests/test.js  (Node.js 18+)
 */
import { describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { CONCEPTS, MAGIC, encode, decode, distance, isCompatible } from '../index.js';

describe('MAGIC', () => {
  it('is 0xCB', () => {
    assert.equal(MAGIC, 0xCB);
  });
});

describe('CONCEPTS', () => {
  it('has 64 string keys', () => {
    const nameKeys = Object.keys(CONCEPTS).filter(k => isNaN(Number(k)));
    assert.equal(nameKeys.length, 63); // 64-slot grid minus reserved hole at byte 39;
  });

  it('CAUSE maps to 8', () => {
    assert.equal(CONCEPTS['CAUSE'], 8);
    assert.equal(CONCEPTS[8], 'CAUSE');
  });

  it('EXIST maps to 0', () => {
    assert.equal(CONCEPTS['EXIST'], 0);
  });

  it('BACK maps to 63', () => {
    assert.equal(CONCEPTS['BACK'], 63);
  });

  it('reserved hole 39 has no entry', () => {
    assert.equal(CONCEPTS[39], undefined);
  });
});

describe('encode', () => {
  it('encodes a sequence correctly', () => {
    const result = encode('CAUSE EXIST BECOME');
    assert.deepEqual(result, new Uint8Array([0xCB, 0x08, 0x00, 0x10]));
  });

  it('prepends magic byte', () => {
    assert.equal(encode('GOAL')[0], 0xCB);
  });

  it('empty string returns magic only', () => {
    assert.deepEqual(encode(''), new Uint8Array([0xCB]));
  });

  it('throws on unknown concept', () => {
    assert.throws(() => encode('FOOBAR'), TypeError);
  });

  it('encodes GOAL to byte 43', () => {
    const result = encode('GOAL');
    assert.equal(result[1], 43);
  });

  it('encodes all 64 concepts without error', () => {
    for (const name of Object.keys(CONCEPTS).filter(k => isNaN(Number(k)))) {
      const result = encode(name);
      assert.equal(result.length, 2);
      assert.equal(result[0], 0xCB);
    }
  });
});

describe('decode', () => {
  it('decodes with magic prefix', () => {
    assert.equal(
      decode(new Uint8Array([0xCB, 0x08, 0x00, 0x10])),
      'CAUSE EXIST BECOME'
    );
  });

  it('decodes without magic prefix', () => {
    assert.equal(decode(new Uint8Array([0x08, 0x00])), 'CAUSE EXIST');
  });

  it('returns empty string for magic-only', () => {
    assert.equal(decode(new Uint8Array([0xCB])), '');
  });

  it('passes through unknown bytes as ?XX', () => {
    const result = decode(new Uint8Array([0xCB, 0x08, 0xFF]));
    assert.ok(result.includes('CAUSE'));
    assert.ok(result.includes('?ff'));
  });

  it('roundtrips cleanly', () => {
    const original = 'INTENT CAUSE ENTITY GOAL BECOME END';
    assert.equal(decode(encode(original)), original);
  });

  it('accepts plain arrays', () => {
    assert.equal(decode([0xCB, 8]), 'CAUSE');
  });
});

describe('distance', () => {
  it('same concept is 0', () => {
    assert.equal(distance(8, 8), 0);
  });

  it('adjacent concepts is 1', () => {
    assert.equal(distance(8, 9), 1);
  });

  it('is symmetric', () => {
    assert.equal(distance(10, 40), distance(40, 10));
  });

  it('EXIST to BACK is 63', () => {
    assert.equal(distance(0, 63), 63);
  });
});

describe('isCompatible', () => {
  it('returns true for encoded sequence', () => {
    assert.ok(isCompatible(encode('CAUSE')));
  });

  it('returns true for bare magic byte', () => {
    assert.ok(isCompatible(new Uint8Array([0xCB])));
  });

  it('returns false for plain text bytes', () => {
    assert.ok(!isCompatible(new TextEncoder().encode('hello')));
  });

  it('returns false for empty', () => {
    assert.ok(!isCompatible(new Uint8Array([])));
  });
});
