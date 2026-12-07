META = dict(
    id="gym.lists.extend-loop", type="rewrite", order=60,
    difficulty=1, minutes=1, world="everyday",
    concepts=["list-methods"],
    core=["extend"],
    title="extend instead of an append loop",
    statement_en="The function appends every item of another collection in a loop. Rewrite it with extend: no loop may remain, and the same list is returned.",
    hints_en=["items.extend(more) adds every item of more to items in place."],
    hints_ru=["items.extend(more) добавляет все элементы more в items на месте."],
    explanation_en="A loop whose only job is append is extend. It takes any iterable, a tuple or a string included: extending with 'ab' adds 'a' and 'b', exactly as the loop would.",
    explanation_ru="Цикл, чья единственная работа – append, это extend. Он принимает любое итерируемое, включая кортеж и строку: extend со строкой 'ab' добавит 'a' и 'b' – ровно как цикл.",
)

VARIANTS = [
    dict(NAME="add_all", ARG="cart", START="'rope'", MORE="['lamp', 'map']", RESULT="['rope', 'lamp', 'map']"),
    dict(NAME="merge_into", ARG="scores", START="1", MORE="(2, 3)", RESULT="[1, 2, 3]"),
    dict(NAME="pack", ARG="bag", START="'tent'", MORE="'ab'", RESULT="['tent', 'a', 'b']"),
]

STARTER = '''
def @NAME@(@ARG@, more):
    for item in more:
        @ARG@.append(item)
    return @ARG@
'''

SOLUTION = '''
def @NAME@(@ARG@, more):
    @ARG@.extend(more)
    return @ARG@
'''

TESTS = '''
def test_extend(ns, check):
    items = [@START@]
    out = ns["@NAME@"](items, @MORE@)
    check(items, @RESULT@, "every item of more is added to the same list")
    check(out is items, True, "the same list comes back")

def test_nothing_more(ns, check):
    items = [@START@]
    ns["@NAME@"](items, [])
    check(items, [@START@], "nothing to add")

def test_extend_used(src, ast_tools, check):
    check(ast_tools.has_loop(src), False, "no loop left")
    check(ast_tools.count_calls(src, "extend"), 1, "extend adds them all")
'''
