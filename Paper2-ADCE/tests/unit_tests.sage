# Lightweight unit tests for the frozen Paper 2 ADCE model.
load("Paper2-ADCE/model/matrices.sage")
load("Paper2-ADCE/model/scalar_openings.sage")
load("Paper2-ADCE/algorithms/image_aggregation.sage")
load("Paper2-ADCE/algorithms/direct_enumeration.sage")

assert len(MESSAGE_PAIRS) == 28
assert tuple(opening_count_table()) == (329,310,262,197,130,73,35,13,3,3,13,35,73,130,197,262,310)
assert sum(opening_count_table()) == 2375
assert all(len(z) == 4 for t in range(q) for z in valid_openings(t))
assert all(all(-2*R <= x <= 2*R for x in v)
           for t in range(q) for tp in range(q)
           for v in difference_histogram(t,tp))

# Canonical Pair 1, STAR: target (15,3,2,10), parameters (0,1,0,1).
m, mp = MESSAGE_PAIRS[0]
target = target_for_pair(m, mp)
assert target == (15,3,2,10)
h1 = difference_histogram(0,1)
h2 = difference_histogram(0,1)
expected = (110035,299370607,143,9360)
assert image_aggregation_stats(h1,h2,target) == expected
assert direct_enumeration_stats(h1,h2,target) == expected
print("UNIT TESTS: PASS")
