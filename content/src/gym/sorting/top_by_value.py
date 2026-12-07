META = dict(
    id="gym.sorting.top-by-value", type="cloze", order=30,
    difficulty=1, minutes=1, world="tennis",
    concepts=["sorted-key", "reverse-sort", "lambda"],
    core=["sorted-key", "items"],
    title="Top players from a dict",
    statement_en="Fill in the two blanks so ranking lists (name, score) pairs, highest score first, and top holds the leading names.",
    hints_en=["A dict gives its (key, value) pairs through .items(); highest first is reverse=True."],
    hints_ru=["Словарь отдаёт пары (ключ, значение) через .items(); сначала наибольшие – reverse=True."],
    explanation_en="Sorting a dict by value is sorted(d.items(), key=lambda kv: kv[1], reverse=True): items gives the pairs, the key picks the value, reverse puts the biggest first. Slicing the result gives the top n.",
    explanation_ru="Сортировка словаря по значению – это sorted(d.items(), key=lambda kv: kv[1], reverse=True): items даёт пары, key выбирает значение, reverse ставит большие первыми. Срез результата даёт первые n.",
)

VARIANTS = [
    dict(SCORES="'Ada': 1200, 'Byte': 1450, 'Pixel': 1320", N="2", TOP="['Byte', 'Pixel']"),
    dict(SCORES="'lake': 900, 'sunrise': 1200, 'bear': 2580, 'drone': 40", N="3", TOP="['bear', 'sunrise', 'lake']"),
    dict(SCORES="'BTC': 3, 'ETH': 7, 'KAS': 5", N="1", TOP="['ETH']"),
]

STARTER = '''
scores = {@SCORES@}
ranking = sorted(scores.___(), key=lambda kv: kv[1], reverse=___)
top = [name for name, score in ranking[:@N@]]
'''

SOLUTION = '''
scores = {@SCORES@}
ranking = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
top = [name for name, score in ranking[:@N@]]
'''

TESTS = '''
def test_top(ns, check):
    check(ns["top"], @TOP@, "top")

def test_ranking_pairs(ns, check):
    check(type(ns["ranking"][0]), tuple, "ranking holds (name, score) pairs")
'''
