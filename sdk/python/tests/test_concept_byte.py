"""Tests for the concept-byte Python SDK."""

import pytest
from concept_byte import (
    CONCEPTS,
    MAGIC,
    encode,
    decode,
    distance,
    is_compatible,
    UnknownConceptError,
)


class TestConstants:
    def test_magic_byte(self):
        assert MAGIC == 0xCB

    def test_all_64_concepts_present(self):
        # Count string keys only
        name_keys = [k for k in CONCEPTS if isinstance(k, str)]
        assert len(name_keys) == 63  # 64-slot grid minus 1 reserved hole at byte 39

    def test_bidirectional_lookup(self):
        assert CONCEPTS["CAUSE"] == 8
        assert CONCEPTS[8] == "CAUSE"

    def test_reserved_hole_not_in_table(self):
        # byte 39 is the reserved hole
        assert 39 not in CONCEPTS

    def test_row_boundaries(self):
        # First and last of each row
        assert CONCEPTS["EXIST"] == 0
        assert CONCEPTS["BACK"] == 63


class TestEncode:
    def test_single_concept(self):
        result = encode("CAUSE")
        assert result == bytes([0xCB, 0x08])

    def test_multiple_concepts(self):
        result = encode("CAUSE EXIST BECOME")
        assert result == bytes([0xCB, 0x08, 0x00, 0x10])

    def test_magic_prefix_present(self):
        result = encode("GOAL")
        assert result[0] == 0xCB

    def test_empty_string(self):
        result = encode("")
        assert result == bytes([0xCB])

    def test_unknown_concept_raises(self):
        with pytest.raises(UnknownConceptError):
            encode("FOOBAR")

    def test_all_63_encodeable(self):
        for name in [k for k in CONCEPTS if isinstance(k, str)]:
            result = encode(name)
            assert len(result) == 2
            assert result[0] == 0xCB

    def test_ai_row(self):
        result = encode("INTENT GOAL CONFIDENCE PRIORITY")
        assert result == bytes([0xCB, 0x28, 0x2B, 0x2E, 0x2F])


class TestDecode:
    def test_with_magic(self):
        assert decode(bytes([0xCB, 0x08, 0x00, 0x10])) == "CAUSE EXIST BECOME"

    def test_without_magic(self):
        assert decode(bytes([0x08, 0x00])) == "CAUSE EXIST"

    def test_empty_magic_only(self):
        assert decode(bytes([0xCB])) == ""

    def test_unknown_byte_passthrough(self):
        result = decode(bytes([0xCB, 0x08, 0xFF]))
        assert "CAUSE" in result
        assert "?ff" in result

    def test_roundtrip(self):
        original = "INTENT CAUSE ENTITY GOAL BECOME END"
        assert decode(encode(original)) == original


class TestDistance:
    def test_same_concept(self):
        assert distance(8, 8) == 0

    def test_adjacent(self):
        assert distance(8, 9) == 1  # CAUSE vs PART_OF

    def test_same_row(self):
        assert distance(0, 7) == 7  # EXIST vs UNKNOWN

    def test_cross_row(self):
        assert distance(0, 63) == 63  # EXIST vs BACK

    def test_symmetric(self):
        assert distance(10, 40) == distance(40, 10)


class TestIsCompatible:
    def test_valid_sequence(self):
        assert is_compatible(encode("CAUSE")) is True

    def test_plain_text(self):
        assert is_compatible(b"hello world") is False

    def test_empty_bytes(self):
        assert is_compatible(b"") is False

    def test_magic_only(self):
        assert is_compatible(bytes([0xCB])) is True
