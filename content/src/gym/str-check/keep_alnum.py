META = dict(
    id="gym.str-check.keep-alnum", type="cloze", order=90,
    difficulty=1, minutes=1, world="everyday",
    concepts=["str-methods", "str-case"],
    core=["str-tests", "case", "join"],
    title="Letters and digits only",
    statement_en="Fill in the two blanks so normalize keeps only letters and digits, lowercased: 'Taco cat!' becomes 'tacocat'.",
    hints_en=["The filter is the method that is True for a letter or a digit; the transformation lowers the case."],
    hints_ru=["Фильтр – метод, истинный для буквы или цифры; преобразование понижает регистр."],
    explanation_en="One join over a generator: the if keeps what isalnum accepts, the expression lowercases it. This is the normalisation step of every palindrome and slug task.",
    explanation_ru="Один join по генератору: if оставляет то, что принимает isalnum, выражение понижает регистр. Это шаг нормализации в каждой задаче про палиндромы и slug.",
)

VARIANTS = [
    dict(TEXT="Taco cat!", OUT="tacocat"),
    dict(TEXT="R2-D2", OUT="r2d2"),
    dict(TEXT="No lemon, no melon", OUT="nolemonnomelon"),
]

STARTER = '''
def normalize(text):
    """Lowercase letters and digits only."""
    return "".join(ch.___() for ch in text if ch.___())
'''

SOLUTION = '''
def normalize(text):
    """Lowercase letters and digits only."""
    return "".join(ch.lower() for ch in text if ch.isalnum())
'''

TESTS = '''
def test_normalize(ns, check):
    check(ns["normalize"]("@TEXT@"), "@OUT@", "normalize('@TEXT@')")

def test_nothing_left(ns, check):
    check(ns["normalize"]("?!"), "", "only symbols")
'''
