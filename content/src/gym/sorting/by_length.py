META = dict(
    id="gym.sorting.by-length", type="rewrite", order=10,
    difficulty=2, minutes=2, world="game",
    concepts=["sorted-key", "len"],
    core=["sorted-key", "len"],
    title="sorted with key instead of swapping",
    statement_en="The function orders words by length with two nested loops that swap elements. Rewrite it with sorted and a key: no loop may remain. Words of equal length must keep their original order.",
    hints_en=["sorted(words, key=len) compares lengths; add reverse=True for longest first. sorted is stable, so ties keep their order."],
    hints_ru=["sorted(words, key=len) сравнивает длины; добавь reverse=True, чтобы длинные шли первыми. sorted устойчива, поэтому равные сохраняют порядок."],
    explanation_en="The hand-written swap sort is quadratic and unstable: equal lengths can come out shuffled. sorted with key=len is O(n log n), stable, and says in two words what it compares.",
    explanation_ru="Ручная сортировка обменами квадратична и неустойчива: слова равной длины могут перемешаться. sorted с key=len – O(n log n), устойчива и двумя словами говорит, что сравнивает.",
)

VARIANTS = [
    dict(NAME="shortest_first", CMP="<", REV="", SAMPLE="['ccc', 'a', 'bb', 'dd']", EXPECT="['a', 'bb', 'dd', 'ccc']"),
    dict(NAME="longest_first", CMP=">", REV=", reverse=True", SAMPLE="['fig', 'apple', 'kiwi', 'plum']", EXPECT="['apple', 'kiwi', 'plum', 'fig']"),
    dict(NAME="by_length", CMP="<", REV="", SAMPLE="['serve', 'ace', 'lob', 'volley']", EXPECT="['ace', 'lob', 'serve', 'volley']"),
]

STARTER = '''
def @NAME@(words):
    result = list(words)
    for i in range(len(result)):
        for j in range(i + 1, len(result)):
            if len(result[j]) @CMP@ len(result[i]):
                result[i], result[j] = result[j], result[i]
    return result
'''

EXAMPLES = [
    {"call": "@NAME@(@SAMPLE@)", "expected": "@EXPECT@"},
]

SOLUTION = '''
def @NAME@(words):
    return sorted(words, key=len@REV@)
'''

TESTS = '''
def test_sample(ns, check):
    check(ns["@NAME@"](@SAMPLE@), @EXPECT@, "@NAME@(@SAMPLE@)")

def test_input_untouched(ns, check):
    words = ["bb", "a"]
    ns["@NAME@"](words)
    check(words, ["bb", "a"], "the input list is not reordered")

def test_sorted_with_key(src, ast_tools, check):
    import ast
    check(ast_tools.has_loop(src), False, "no loop left")
    calls = [n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "sorted"]
    check(any(k.arg == "key" for c in calls for k in c.keywords), True, "sorted is called with key=")
'''
