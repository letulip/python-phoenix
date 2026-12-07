META = dict(
    id="gym.sets.fast-lookup", type="rewrite", order=40,
    difficulty=2, minutes=2, world="bybit",
    concepts=["set-basics", "in-operator"],
    core=["in", "set-ops"],
    title="Build the set once",
    statement_en="allowed arrives as a list, so every 'in' scans it: O(n·m) for n items and m allowed ones. Build a set from allowed once, before the comprehension, and check membership against it. Behaviour must not change.",
    hints_en=["allowed_set = set(allowed) on its own line, then use allowed_set inside the comprehension."],
    hints_ru=["allowed_set = set(allowed) отдельной строкой, затем allowed_set внутри включения."],
    explanation_en="'in' on a list scans, 'in' on a set hashes: O(m) versus O(1) per check. Building the set inside the comprehension would rebuild it for every item and lose the gain, so it goes on its own line first.",
    explanation_ru="in по списку перебирает, in по множеству хэширует: O(m) против O(1) на проверку. Построить множество внутри включения значит строить его заново для каждого элемента и потерять выигрыш, поэтому оно идёт отдельной строкой до него.",
)

VARIANTS = [
    dict(NAME="allowed_only", ARG="names", SAMPLE="['ann', 'eve', 'bob'], ['bob', 'ann']", EXPECT="['ann', 'bob']"),
    dict(NAME="listed_coins", ARG="symbols", SAMPLE="['BTC', 'DOGE', 'ETH'], ['ETH', 'BTC', 'KAS']", EXPECT="['BTC', 'ETH']"),
    dict(NAME="known_tags", ARG="tags", SAMPLE="['#a', '#b', '#a'], ['#a']", EXPECT="['#a', '#a']"),
]

STARTER = '''
def @NAME@(@ARG@, allowed):
    return [x for x in @ARG@ if x in allowed]
'''

EXAMPLES = [
    {"call": "@NAME@(@SAMPLE@)", "expected": "@EXPECT@"},
]

SOLUTION = '''
def @NAME@(@ARG@, allowed):
    allowed_set = set(allowed)
    return [x for x in @ARG@ if x in allowed_set]
'''

TESTS = '''
def test_sample(ns, check):
    check(ns["@NAME@"](@SAMPLE@), @EXPECT@, "@NAME@(@SAMPLE@), order and repeats kept")

def test_set_built_once(src, ast_tools, check):
    import ast
    tree = ast.parse(src)
    check(ast_tools.count_calls(src, "set"), 1, "set() is called once")
    inside = any(isinstance(n, ast.Call) and getattr(n.func, "id", "") == "set"
                 for comp in ast.walk(tree) if isinstance(comp, (ast.ListComp, ast.GeneratorExp))
                 for n in ast.walk(comp))
    check(inside, False, "the set is built before the comprehension, not inside it")
'''
