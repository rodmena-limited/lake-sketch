"""Print the lake-sketch golden values quoted in the module specification."""
import struct
import xxhash
from sketch_ref import HLL, KLL, cap_at_depth

if __name__ == "__main__":
    h = HLL(10)
    h.update(b"a")
    s = h.serialize()
    print("HLL p=10 after update(b'a'): nonzero registers", [(i, r) for i, r in enumerate(h.reg) if r],
          "| estimate", repr(h.estimate()), "| bytes", len(s), "| xxh3_64", hex(xxhash.xxh3_64_intdigest(s)))
    h = HLL(12)
    for i in range(1000):
        h.update(struct.pack("<q", i))
    s = h.serialize()
    print("HLL p=12 after int64 0..999: estimate", repr(h.estimate()), "| bytes", len(s),
          "| xxh3_64", hex(xxhash.xxh3_64_intdigest(s)))
    print("KLL capacities k=200:", [cap_at_depth(200, d) for d in range(10)])
    print("KLL capacities k=64:", [cap_at_depth(64, d) for d in range(6)])
    k = KLL(200, 1)
    for i in range(1000):
        k.update(float(i))
    s = k.serialize()
    print("KLL k=200 seed=1 after 0.0..999.0: levels", [len(l) for l in k.levels], "| compactions", k.compactions,
          "| rng_state", hex(k.rng), "| quantile(0.5)", k.quantile(0.5), "| rank(499.0)", k.rank(499.0),
          "| bytes", len(s), "| xxh3_64", hex(xxhash.xxh3_64_intdigest(s)))
    k = KLL(64, 0)
    for i in range(100):
        k.update(float(i))
    print("KLL k=64 seed=0 after 0.0..99.0: levels", [len(l) for l in k.levels], "| first 56 bytes", k.serialize()[:56].hex())
