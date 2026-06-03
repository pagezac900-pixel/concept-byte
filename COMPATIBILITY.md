# Making Your Project concept-byte Compatible

To make any project concept-byte compatible, import one of the reference SDKs (`pip install concept-byte`, `cargo add concept-byte`, or `npm install concept-byte`), replace any string-keyed or integer-keyed memory, packet, or token table with the 64-entry concept map, prefix all binary sequences with the magic byte `0xCB`, and ensure your implementation passes unknown bytes through without error rather than rejecting them — your existing logic stays the same, only the address space changes.

Add the badge: concept-byte v0.1 compatible
