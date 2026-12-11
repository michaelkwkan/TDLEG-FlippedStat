# AI-generated code, checked by running (Python 3.12.3).
# The repaired function, with the tests written first.
def mean_journey(x):
    vals = [v for v in x if v is not None]
    return sum(vals) / len(vals) if vals else None

assert mean_journey([30, 40]) == 35
assert mean_journey([30, 40, None]) == 35
assert mean_journey([None, None]) is None
assert mean_journey([]) is None
print("all tests passed")
print("mean_journey([30, 40, None]) =",
      mean_journey([30, 40, None]))
print("mean_journey([None, None]) =",
      mean_journey([None, None]))
