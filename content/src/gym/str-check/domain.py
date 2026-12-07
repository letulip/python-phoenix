META = dict(
    id="gym.str-check.domain", type="cloze", order=60,
    difficulty=1, minutes=1, world="everyday",
    concepts=["find-in", "string-slicing"],
    core=["find", "slice"],
    title="The part after @",
    statement_en="Fill in the two blanks: find the position of '@' and return everything after it, or '' when the address has no '@'.",
    hints_en=["find gives the index of '@', or -1 when it is missing; the slice starts one character after it."],
    hints_ru=["find даёт индекс '@' или -1, если его нет; срез начинается на символ позже."],
    explanation_en="find plus a slice is the classic 'cut after a marker' pair. The -1 check matters: without it, email[-1 + 1:] is the whole string, which looks like an answer and is not one.",
    explanation_ru="find и срез – классическая пара «отрезать после метки». Проверка на -1 важна: без неё email[-1 + 1:] вернёт всю строку, которая похожа на ответ, но им не является.",
)

VARIANTS = [
    dict(EMAIL="ada@phoenix.dev", DOMAIN="phoenix.dev", PLAIN="nobody"),
    dict(EMAIL="byte@ship.io", DOMAIN="ship.io", PLAIN="captain"),
    dict(EMAIL="timmy@game.zone", DOMAIN="game.zone", PLAIN="timmy.game"),
]

STARTER = '''
def domain(email):
    """The part after the at sign, or '' when there is none."""
    at = email.___("@")
    return email[at + 1:] if at != ___ else ""
'''

SOLUTION = '''
def domain(email):
    """The part after the at sign, or '' when there is none."""
    at = email.find("@")
    return email[at + 1:] if at != -1 else ""
'''

TESTS = '''
def test_domain(ns, check):
    check(ns["domain"]("@EMAIL@"), "@DOMAIN@", "domain('@EMAIL@')")

def test_no_at(ns, check):
    check(ns["domain"]("@PLAIN@"), "", "an address without the at sign")
'''
