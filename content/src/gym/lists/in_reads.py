META = dict(
    id="gym.lists.in-reads", type="predict", order=90,
    difficulty=2, minutes=1, world="game",
    concepts=["in-operator"],
    core=["in"],
    title="What in looks at",
    statement_en="Write what this code prints, one line per print: two booleans separated by a space on each line.",
    hints_en=["in on a dict checks the keys, never the values; in on a string looks for a substring and minds the case; in on a list compares whole items."],
    hints_ru=["in по словарю проверяет ключи, никогда значения; in по строке ищет подстроку и различает регистр; in по списку сравнивает элементы целиком."],
    explanation_en="'in' asks the container, and each container answers its own question: a dict about keys (use 'in d.values()' for values), a string about substrings, a list about equal items.",
    explanation_ru="in спрашивает контейнер, и каждый отвечает на свой вопрос: словарь – про ключи (для значений – in d.values()), строка – про подстроки, список – про равные элементы.",
)

VARIANTS = [
    dict(STOCK="'potion': 3, 'arrow': 20", K="potion", V="3", SUB="ar", WORD="arrow", L="1, 2"),
    dict(STOCK="'rope': 1", K="Rope", V="1", SUB="pe", WORD="rope", L="0"),
    dict(STOCK="'BTC': 68000, 'ETH': 3500", K="ETH", V="68000", SUB="BTC", WORD="btc", L="3"),
]

SNIPPET = '''
stock = {@STOCK@}
print("@K@" in stock, @V@ in stock)
print("@SUB@" in "@WORD@", [@L@] in [[@L@], [0]])
'''
