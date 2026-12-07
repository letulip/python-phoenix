META = dict(
    id="gym.sets.set-reads", type="predict", order=30,
    difficulty=1, minutes=1, world="neutral",
    concepts=["set-ops"],
    core=["set-ops"],
    title="Read union, intersection, difference",
    statement_en="Write what this code prints, one line per print. Every set is printed sorted, so the order is fixed.",
    hints_en=["| is everything from both, & what both have, a - b what only a has, ^ what exactly one of them has."],
    hints_ru=["| – всё из обоих, & – общее, a - b – то, что есть только в a, ^ – то, что есть ровно в одном из них."],
    explanation_en="The four operators answer the four questions you ask about two groups. Difference is not symmetric, a - b and b - a differ, and ^ is both differences together.",
    explanation_ru="Четыре оператора отвечают на четыре вопроса о двух группах. Разность несимметрична: a - b и b - a разные, а ^ – обе разности вместе.",
)

VARIANTS = [
    dict(A="1, 2, 3", B="2, 3, 4"),
    dict(A="'ann', 'bob'", B="'bob', 'cid', 'dan'"),
    dict(A="5, 10", B="5, 10"),
]

SNIPPET = '''
a = {@A@}
b = {@B@}
print(sorted(a | b))
print(sorted(a & b))
print(sorted(a - b), sorted(b - a))
print(len(a ^ b))
'''
