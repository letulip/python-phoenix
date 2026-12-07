META = dict(
    id="gym.builtins.while-to-range", type="rewrite", order=30,
    difficulty=1, minutes=2, world="everyday",
    concepts=["range", "while-loop"],
    core=["range"],
    title="A counting while is a range",
    statement_en="The function collects numbers with a while loop and a hand-held counter. Rewrite it as list(range(...)): no while loop and no += may remain. Behaviour must not change, small n included.",
    hints_en=["Read the three parts of the loop: the start value, the condition (that is the stop; '<=' means stop + 1) and the step."],
    hints_ru=["Прочитай три части цикла: начальное значение, условие (это stop; '<=' значит stop + 1) и шаг."],
    explanation_en="A while loop that starts a counter, compares it with a limit and adds a fixed step is range written by hand: start, stop and step are all there, spread over three lines where an off-by-one can hide.",
    explanation_ru="Цикл while, который заводит счётчик, сравнивает его с пределом и прибавляет постоянный шаг, – это range, написанный руками: start, stop и step на месте, только разнесены на три строки, где прячется ошибка на единицу.",
)

VARIANTS = [
    dict(NAME="evens_below", START="0", CMP="<", STEP="2", RANGE="range(0, n, 2)", SAMPLE="7", EXPECT="[0, 2, 4, 6]", SMALL="0"),
    dict(NAME="one_to", START="1", CMP="<=", STEP="1", RANGE="range(1, n + 1)", SAMPLE="4", EXPECT="[1, 2, 3, 4]", SMALL="0"),
    dict(NAME="fives_up_to", START="5", CMP="<=", STEP="5", RANGE="range(5, n + 1, 5)", SAMPLE="20", EXPECT="[5, 10, 15, 20]", SMALL="4"),
]

STARTER = '''
def @NAME@(n):
    result = []
    i = @START@
    while i @CMP@ n:
        result.append(i)
        i += @STEP@
    return result
'''

EXAMPLES = [
    {"call": "@NAME@(@SAMPLE@)", "expected": "@EXPECT@"},
]

SOLUTION = '''
def @NAME@(n):
    return list(@RANGE@)
'''

TESTS = '''
def test_sample(ns, check):
    check(ns["@NAME@"](@SAMPLE@), @EXPECT@, "@NAME@(@SAMPLE@)")

def test_small(ns, check):
    check(ns["@NAME@"](@SMALL@), [], "@NAME@(@SMALL@)")

def test_range(src, ast_tools, check):
    check(ast_tools.has_while(src), False, "no while loop left")
    check(ast_tools.count_nodes(src, "AugAssign"), 0, "no hand-held counter left")
    check(ast_tools.count_calls(src, "range"), 1, "range does the counting")
'''
