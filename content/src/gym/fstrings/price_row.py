META = dict(
    id="gym.fstrings.price-row", type="cloze", order=10,
    difficulty=1, minutes=1, world="everyday",
    concepts=["format-spec"],
    core=["fstring-spec"],
    title="One aligned price row",
    statement_en="Fill in the two format specs: the name left-aligned in the width the comment names, the price right-aligned in 8 characters with exactly two decimals.",
    hints_en=["Left-aligned in w is <w; right-aligned in 8 with two decimals is >8.2f."],
    hints_ru=["Влево в ширину w – это <w; вправо в 8 с двумя знаками – >8.2f."],
    explanation_en="The spec is [align][width][.precision][type]: < and > choose the side, the number is the width, .2f fixes two decimals. Every row comes out the same width, so a column lines up without any len().",
    explanation_ru="Спецификатор – это [выравнивание][ширина][.точность][тип]: < и > выбирают сторону, число – ширина, .2f фиксирует два знака. Каждая строка выходит одной ширины, и столбец выравнивается без всякого len().",
)

VARIANTS = [
    dict(W="10", NAME="tea", PRICE="3.5", PRICE_TEXT="3.50", NAME2="croissant", PRICE2="12", PRICE2_TEXT="12.00"),
    dict(W="12", NAME="BTC", PRICE="68000", PRICE_TEXT="68000.00", NAME2="ETH", PRICE2="3500.25", PRICE2_TEXT="3500.25"),
    dict(W="6", NAME="ace", PRICE="0.5", PRICE_TEXT="0.50", NAME2="lob", PRICE2="1.999", PRICE2_TEXT="2.00"),
]

STARTER = '''
def row(name, price):
    # name left-aligned in @W@ characters, price right-aligned in 8 with exactly 2 decimals
    return f"{name:___}{price:___}"
'''

SOLUTION = '''
def row(name, price):
    return f"{name:<@W@}{price:>8.2f}"
'''

TESTS = '''
def test_first_row(ns, check):
    check(ns["row"]("@NAME@", @PRICE@), "@NAME@".ljust(@W@) + "@PRICE_TEXT@".rjust(8), "row('@NAME@', @PRICE@)")

def test_second_row(ns, check):
    check(ns["row"]("@NAME2@", @PRICE2@), "@NAME2@".ljust(@W@) + "@PRICE2_TEXT@".rjust(8), "row('@NAME2@', @PRICE2@)")
'''
