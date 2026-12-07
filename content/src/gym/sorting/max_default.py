META = dict(
    id="gym.sorting.max-default", type="rewrite", order=60,
    difficulty=1, minutes=1, world="bybit",
    concepts=["min-max-key"],
    core=["min-max-key"],
    title="max with default instead of an empty check",
    statement_en="The function guards an empty input with an if before calling max. Rewrite it as one call with default=: no if may remain.",
    hints_en=["max(values, default=None) returns None for an empty input instead of raising ValueError."],
    hints_ru=["max(values, default=None) возвращает None для пустого входа вместо ValueError."],
    explanation_en="max and min raise ValueError on an empty iterable; default= turns that into a value. It also works on generators, where 'if not values' would not even tell you whether anything is coming.",
    explanation_ru="max и min бросают ValueError на пустом итерируемом; default= превращает это в значение. И работает на генераторах, где if not values даже не скажет, придёт ли что-нибудь.",
)

VARIANTS = [
    dict(NAME="best_score", ARG="scores", SAMPLE="[61, 75, 48]", EXPECT="75"),
    dict(NAME="top_price", ARG="prices", SAMPLE="[68000, 71000, 69500]", EXPECT="71000"),
    dict(NAME="highest", ARG="values", SAMPLE="[-3, -1, -7]", EXPECT="-1"),
]

STARTER = '''
def @NAME@(@ARG@):
    if not @ARG@:
        return None
    return max(@ARG@)
'''

EXAMPLES = [
    {"call": "@NAME@(@SAMPLE@)", "expected": "@EXPECT@"},
]

SOLUTION = '''
def @NAME@(@ARG@):
    return max(@ARG@, default=None)
'''

TESTS = '''
def test_sample(ns, check):
    check(ns["@NAME@"](@SAMPLE@), @EXPECT@, "@NAME@(@SAMPLE@)")

def test_empty(ns, check):
    check(ns["@NAME@"]([]), None, "@NAME@([])")

def test_generator(ns, check):
    check(ns["@NAME@"](x for x in []), None, "an empty generator")

def test_default(src, ast_tools, check):
    import ast
    check(ast_tools.count_nodes(src, "If"), 0, "no if left")
    calls = [n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "max"]
    check(any(k.arg == "default" for c in calls for k in c.keywords), True, "max is called with default=")
'''
