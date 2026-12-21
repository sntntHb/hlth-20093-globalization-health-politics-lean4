import random
from fractions import Fraction
rng = random.Random(20093)
for _ in range(5000):
    B = Fraction(rng.randint(1000, 10000), 1); p1 = Fraction(rng.randint(10, 80), 1); p0 = p1 + Fraction(rng.randint(10, 200), 1)
    assert B / p1 - B / p0 == (B * (p0 - p1)) / (p0 * p1) > 0
    E = Fraction(rng.randint(100, 5000), 1); h1 = Fraction(rng.randint(5, 40), 100); h0 = h1 + Fraction(rng.randint(1, 40), 100)
    assert E * h0 - E * h1 == E * (h0 - h1) > 0
assert Fraction(6000, 50) - Fraction(6000, 150) == 80
print("HLTH-20093 VERIFY_ALL_PASS (5000 trials)")
