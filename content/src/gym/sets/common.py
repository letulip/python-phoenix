META = dict(
    id="gym.sets.common", type="rewrite", order=20,
    difficulty=1, minutes=1, world="everyday",
    concepts=["set-ops"],
    core=["set-ops"],
    title="Common items with &",
    statement_en="The function collects the items two lists have in common with a loop and a duplicates check. Rewrite it with a set intersection: no loop may remain. The result stays sorted.",
    hints_en=["sorted(set(a) & set(b)) is the whole body."],
    hints_ru=["sorted(set(a) & set(b)) – всё тело функции."],
    explanation_en="& is 'in both', and as a set operation it drops duplicates for free, so the 'x not in result' check disappears with the loop. Sorting at the end gives the order a set cannot.",
    explanation_ru="& – это «есть в обоих», и как операция над множествами она бесплатно убирает дубликаты, поэтому проверка x not in result исчезает вместе с циклом. Сортировка в конце даёт порядок, которого у множества нет.",
)

VARIANTS = [
    dict(NAME="both_days", A="['ann', 'bob', 'cid']", B="['cid', 'ann', 'dan']", EXPECT="['ann', 'cid']"),
    dict(NAME="shared_tags", A="['#lake', '#sun', '#lake']", B="['#sun', '#bear']", EXPECT="['#sun']"),
    dict(NAME="common_coins", A="['BTC', 'ETH']", B="['ETH', 'BTC', 'KAS']", EXPECT="['BTC', 'ETH']"),
]

STARTER = '''
def @NAME@(a, b):
    result = []
    for x in a:
        if x in b and x not in result:
            result.append(x)
    return sorted(result)
'''

EXAMPLES = [
    {"call": "@NAME@(@A@, @B@)", "expected": "@EXPECT@"},
]

SOLUTION = '''
def @NAME@(a, b):
    return sorted(set(a) & set(b))
'''

TESTS = '''
def test_sample(ns, check):
    check(ns["@NAME@"](@A@, @B@), @EXPECT@, "@NAME@(@A@, @B@)")

def test_nothing_common(ns, check):
    check(ns["@NAME@"](["x"], ["y"]), [], "nothing in common")

def test_intersection(src, ast_tools, check):
    check(ast_tools.has_loop(src), False, "no loop left")
    check(ast_tools.count_nodes(src, "BitAnd") + ast_tools.count_calls(src, "intersection") >= 1, True, "a set intersection is used")
'''
