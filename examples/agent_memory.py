"""
agent_memory.py — concept-byte example: AI agent memory store

Demonstrates storing memories as concept-byte sequences and retrieving
them by semantic distance — no embedding model, no vector index.

Run:
    cd sdk/python && pip install -e .
    python ../../examples/agent_memory.py
"""

from concept_byte import CONCEPTS, encode, decode, distance

# ---------------------------------------------------------------------------
# A minimal in-memory store keyed by concept-byte sequences.
# Keys are bytes objects; values are arbitrary text.
# ---------------------------------------------------------------------------

class ConceptMemoryStore:
    """
    A semantic memory store keyed by concept-byte sequences.

    Retrieval is by minimum semantic distance: the query concept byte is
    compared against the first payload byte of each stored key. No model,
    no index, no external dependency.
    """

    def __init__(self) -> None:
        self._store: dict[bytes, str] = {}

    def remember(self, concept_sequence: str, value: str) -> None:
        """
        Store *value* under the concept-byte key for *concept_sequence*.

        Parameters
        ----------
        concept_sequence:
            Space-separated canonical concept names, e.g. ``"GOAL ENTITY"``.
        value:
            Arbitrary text to associate with this key.
        """
        key = encode(concept_sequence)
        self._store[key] = value
        print(f"  stored  [{concept_sequence}] => {value!r}")
        print(f"          key bytes: {key.hex()}")

    def recall(self, query_concept: str) -> list[tuple[int, str, str]]:
        """
        Retrieve all memories, sorted by semantic distance to *query_concept*.

        Returns a list of (distance, decoded_key, value) tuples.
        """
        if query_concept not in CONCEPTS:
            raise ValueError(f"Unknown concept: {query_concept!r}")
        query_byte = CONCEPTS[query_concept]
        results = []
        for key, value in self._store.items():
            # Compare against the first concept byte in the key (after magic)
            if len(key) >= 2:
                key_byte = key[1]
                d = distance(query_byte, key_byte)
                results.append((d, decode(key), value))
        results.sort(key=lambda x: x[0])
        return results

    def dump(self) -> None:
        """Print all stored entries."""
        print("\n--- Memory store contents ---")
        for key, value in self._store.items():
            print(f"  {decode(key)!r:30s}  =>  {value!r}")
        print("-----------------------------\n")


# ---------------------------------------------------------------------------
# Demo
# ---------------------------------------------------------------------------

def main() -> None:
    store = ConceptMemoryStore()

    print("=== Storing memories ===\n")
    store.remember("GOAL ENTITY",        "user wants to create a new project")
    store.remember("GOAL STATE",         "system needs to reach active state")
    store.remember("INTENT CAUSE",       "agent plans to trigger a build")
    store.remember("CAUSE EXIST",        "if an entity exists, proceed")
    store.remember("RELATION CONNECTED", "service A is linked to service B")
    store.remember("ENTITY BECOME",      "schema migrated to v2 format")
    store.remember("CONFIDENCE GOAL",    "confidence in completing the goal: 0.82")
    store.remember("PRIORITY CHANGE",    "high-priority state change queued")

    store.dump()

    # --- Semantic retrieval ---
    print("=== Semantic retrieval ===\n")

    for query in ["GOAL", "CAUSE", "ENTITY", "INTENT"]:
        print(f"Query: {query!r}  (byte {CONCEPTS[query]})")
        results = store.recall(query)
        for i, (d, key_name, value) in enumerate(results[:3]):
            print(f"  [{i+1}] dist={d:2d}  key={key_name!r:25s}  =>  {value!r}")
        print()

    # --- Wire format demonstration ---
    print("=== Wire format ===\n")
    packet = encode("INTENT CAUSE CONNECTED ENTITY")
    print(f"Sequence:    INTENT CAUSE CONNECTED ENTITY")
    print(f"Hex:         {packet.hex()}")
    print(f"Magic prefix: 0x{packet[0]:02X} ({'present' if packet[0] == 0xCB else 'MISSING'})")
    print(f"Payload:      {' '.join(f'0x{b:02X}' for b in packet[1:])}")
    print(f"Decoded:      {decode(packet)!r}")
    print()

    # --- Distance matrix for AI row ---
    print("=== Semantic distances within AI row (bytes 40–47) ===\n")
    ai_concepts = ["INTENT", "ENTITY", "STATE", "GOAL",
                   "RELATION", "CHANGE", "CONFIDENCE", "PRIORITY"]
    header = f"{'':12s}" + "".join(f"{c[:7]:>10s}" for c in ai_concepts)
    print(header)
    for a in ai_concepts:
        row = f"{a[:11]:12s}"
        for b in ai_concepts:
            d = distance(CONCEPTS[a], CONCEPTS[b])
            row += f"{d:>10d}"
        print(row)
    print()

    # --- Nearest-neighbour retrieval by concept distance ---
    print("=== Nearest-neighbour query: find all memories close to GOAL ===\n")
    results = store.recall("GOAL")
    for d, key_name, value in results:
        marker = "<< exact" if d == 0 else (f"  dist={d}" if d <= 3 else f"  dist={d}")
        print(f"  {marker:12s}  {key_name!r:25s}  {value!r}")

    print("\nDone.")


if __name__ == "__main__":
    main()
