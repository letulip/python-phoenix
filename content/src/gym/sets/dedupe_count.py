META = dict(
    id="gym.sets.dedupe-count", type="rewrite", order=10,
    difficulty=1, minutes=1, world="shorts",
    concepts=["set-basics", "len"],
    core=["set-ops", "len"],
    title="Count distinct with a set",
    statement_en="The function counts distinct items by building a list of the ones already seen. Rewrite it with a set: no loop may remain.",
    hints_en=["len(set(items)) is the number of distinct items."],
    hints_ru=["len(set(items)) – число разных элементов."],
    explanation_en="The seen-list version is quadratic: every 'not in seen' scans the list. A set drops duplicates in one pass, and len counts what is left.",
    explanation_ru="Версия со списком seen квадратична: каждое not in seen сканирует список. Множество убирает дубликаты за один проход, а len считает остаток.",
)

VARIANTS = [
    dict(NAME="unique_viewers", ARG="viewers", SAMPLE="['ann', 'bob', 'ann', 'cid', 'bob']", EXPECT="3"),
    dict(NAME="distinct_tags", ARG="tags", SAMPLE="['#lake', '#lake', '#sun']", EXPECT="2"),
    dict(NAME="coins_traded", ARG="symbols", SAMPLE="['BTC', 'ETH', 'BTC', 'BTC', 'KAS']", EXPECT="3"),
]

STARTER = '''
def @NAME@(@ARG@):
    seen = []
    for item in @ARG@:
        if item not in seen:
            seen.append(item)
    return len(seen)
'''

EXAMPLES = [
    {"call": "@NAME@(@SAMPLE@)", "expected": "@EXPECT@"},
]

SOLUTION = '''
def @NAME@(@ARG@):
    return len(set(@ARG@))
'''

TESTS = '''
def test_sample(ns, check):
    check(ns["@NAME@"](@SAMPLE@), @EXPECT@, "@NAME@(@SAMPLE@)")

def test_empty(ns, check):
    check(ns["@NAME@"]([]), 0, "@NAME@([])")

def test_set(src, ast_tools, check):
    check(ast_tools.has_loop(src), False, "no loop left")
    check(ast_tools.count_calls(src, "set"), 1, "a set drops the duplicates")
'''
