META = dict(
    id="gym.sorting.cheapest", type="cloze", order=50,
    difficulty=1, minutes=1, world="everyday",
    concepts=["min-max-key", "lambda"],
    core=["min-max-key"],
    title="Cheapest and priciest",
    statement_en="Fill in the two built-ins so cheapest and priciest hold the whole (name, price) pair of the lowest and the highest price.",
    hints_en=["The same key works for both: min picks the smallest price, max the largest, and both return the pair, not the price."],
    hints_ru=["Один и тот же key подходит обоим: min выбирает наименьшую цену, max – наибольшую, и оба возвращают пару, а не цену."],
    explanation_en="min and max with a key return the element that wins, so you can read its name afterwards. Without a key they would compare whole tuples, name first, which is a different question.",
    explanation_ru="min и max с key возвращают победивший элемент, поэтому потом можно прочитать его имя. Без key они сравнивали бы кортежи целиком, начиная с имени, а это другой вопрос.",
)

VARIANTS = [
    dict(ITEMS="('rope', 3), ('lamp', 12), ('map', 7)", LOW="('rope', 3)", HIGH="('lamp', 12)"),
    dict(ITEMS="('BTC', 68000), ('ETH', 3500), ('KAS', 0.1)", LOW="('KAS', 0.1)", HIGH="('BTC', 68000)"),
    dict(ITEMS="('racket', 120), ('balls', 9), ('grip', 9)", LOW="('balls', 9)", HIGH="('racket', 120)"),
]

STARTER = '''
items = [@ITEMS@]   # (name, price)
cheapest = ___(items, key=lambda item: item[1])
priciest = ___(items, key=lambda item: item[1])
'''

SOLUTION = '''
items = [@ITEMS@]
cheapest = min(items, key=lambda item: item[1])
priciest = max(items, key=lambda item: item[1])
'''

TESTS = '''
def test_cheapest(ns, check):
    check(ns["cheapest"], @LOW@, "cheapest (the first one on a tie)")

def test_priciest(ns, check):
    check(ns["priciest"], @HIGH@, "priciest")
'''
