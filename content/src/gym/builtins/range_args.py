META = dict(
    id="gym.builtins.range-args", type="cloze", order=20,
    difficulty=1, minutes=2, world="game",
    concepts=["range"],
    core=["range"],
    title="Three ranges to order",
    statement_en="Fill in the arguments of each range so the three lists match the comments. Each blank is everything inside range(...).",
    hints_en=["Evens: start 0, step 2. A countdown needs a negative step and a stop one past the last number (0 to end at 1). 1..n inclusive needs stop n + 1."],
    hints_ru=["Чётные: start 0, шаг 2. Обратному отсчёту нужен отрицательный шаг и stop на один дальше последнего числа (0, чтобы закончить на 1). 1..n включительно требует stop n + 1."],
    explanation_en="Three shapes cover almost every counting loop: range(0, stop, step) for every step-th number, range(n, 0, -1) for a countdown to 1, range(1, n + 1) for 1..n. In all three the stop value is never produced.",
    explanation_ru="Три формы закрывают почти любой счётный цикл: range(0, stop, step) – каждое step-е число, range(n, 0, -1) – отсчёт до 1, range(1, n + 1) – от 1 до n. Во всех трёх значение stop никогда не выдаётся.",
)

VARIANTS = [
    dict(EVEN_STOP="10", EVENS="[0, 2, 4, 6, 8]", DOWN_FROM="3", DOWN="[3, 2, 1]", N="5", ONE_TO_N="[1, 2, 3, 4, 5]"),
    dict(EVEN_STOP="7", EVENS="[0, 2, 4, 6]", DOWN_FROM="5", DOWN="[5, 4, 3, 2, 1]", N="3", ONE_TO_N="[1, 2, 3]"),
    dict(EVEN_STOP="4", EVENS="[0, 2]", DOWN_FROM="2", DOWN="[2, 1]", N="6", ONE_TO_N="[1, 2, 3, 4, 5, 6]"),
]

STARTER = '''
evens = list(range(___))       # @EVENS@
countdown = list(range(___))   # @DOWN@
one_to_n = list(range(___))    # @ONE_TO_N@
'''

SOLUTION = '''
evens = list(range(0, @EVEN_STOP@, 2))
countdown = list(range(@DOWN_FROM@, 0, -1))
one_to_n = list(range(1, @N@ + 1))
'''

TESTS = '''
def test_evens(ns, check):
    check(ns["evens"], @EVENS@, "evens")

def test_countdown(ns, check):
    check(ns["countdown"], @DOWN@, "countdown")

def test_one_to_n(ns, check):
    check(ns["one_to_n"], @ONE_TO_N@, "one_to_n")
'''
