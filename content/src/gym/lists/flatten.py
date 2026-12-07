META = dict(
    id="gym.lists.flatten", type="cloze", order=70,
    difficulty=1, minutes=1, world="neutral",
    concepts=["list-methods"],
    core=["extend"],
    title="Flatten rows into one list",
    statement_en="Fill in the method so flat holds the items of every row, one level deep, in order.",
    hints_en=["append would put each row in as a single item; you want the row's items."],
    hints_ru=["append положил бы каждую строку как один элемент; нужны элементы строки."],
    explanation_en="extend splices each row's items into the result, so nested rows become one flat list. With append you would get the rows back, still nested.",
    explanation_ru="extend вклеивает элементы каждой строки в результат, и вложенные строки становятся одним плоским списком. С append вернулись бы те же строки, всё ещё вложенные.",
)

VARIANTS = [
    dict(ROWS="[1, 2], [3], []", FLAT="[1, 2, 3]"),
    dict(ROWS="['a'], ['b', 'c']", FLAT="['a', 'b', 'c']"),
    dict(ROWS="[], [0, 0]", FLAT="[0, 0]"),
]

STARTER = '''
rows = [@ROWS@]
flat = []
for row in rows:
    flat.___(row)
'''

SOLUTION = '''
rows = [@ROWS@]
flat = []
for row in rows:
    flat.extend(row)
'''

TESTS = '''
def test_flat(ns, check):
    check(ns["flat"], @FLAT@, "flat")
'''
