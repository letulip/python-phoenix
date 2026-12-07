META = dict(
    id="gym.builtins.isinstance-cloze", type="cloze", order=60,
    difficulty=1, minutes=1, world="bybit",
    concepts=["isinstance", "sum"],
    core=["isinstance", "sum"],
    title="Add up only the numbers",
    statement_en="Fill in the two blanks so total_numbers adds up the ints and floats and skips strings, None and booleans.",
    hints_en=["The first blank is the type-check built-in; the second is the type that is an int but should not count."],
    hints_ru=["Первый пропуск – встроенная проверка типа; второй – тип, который является int, но считаться не должен."],
    explanation_en="sum over a generator with an isinstance filter adds only what qualifies. The tuple (int, float) covers both number types, and excluding bool keeps True from counting as 1.",
    explanation_ru="sum по генератору с фильтром isinstance складывает только подходящее. Кортеж (int, float) покрывает оба числовых типа, а исключение bool не даёт True посчитаться как 1.",
)

VARIANTS = [
    dict(DATA="[1, '2', 3.5, None, True]", TOTAL="4.5"),
    dict(DATA="[10, 20, '30', False]", TOTAL="30"),
    dict(DATA="['x', None, 0.25, 0.25, True, 2]", TOTAL="2.5"),
]

STARTER = '''
def total_numbers(values):
    """Add up the numbers; skip strings, None and booleans."""
    return sum(v for v in values if ___(v, (int, float)) and not isinstance(v, ___))
'''

SOLUTION = '''
def total_numbers(values):
    """Add up the numbers; skip strings, None and booleans."""
    return sum(v for v in values if isinstance(v, (int, float)) and not isinstance(v, bool))
'''

TESTS = '''
def test_total(ns, check):
    check(ns["total_numbers"](@DATA@), @TOTAL@, "total_numbers(@DATA@)")

def test_empty(ns, check):
    check(ns["total_numbers"]([]), 0, "total_numbers([])")
'''
