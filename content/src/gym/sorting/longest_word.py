META = dict(
    id="gym.sorting.longest-word", type="rewrite", order=40,
    difficulty=1, minutes=1, world="game",
    concepts=["min-max-key", "len"],
    core=["min-max-key", "len"],
    title="max with key instead of a best-so-far loop",
    statement_en="The function keeps a best-so-far word in a loop. Rewrite it with max or min and key=len: no loop may remain. On a tie the earlier word must win, as it does now.",
    hints_en=["max(words, key=len) returns the longest word itself; min(words, key=len) the shortest. Both return the first one on a tie."],
    hints_ru=["max(words, key=len) возвращает само самое длинное слово; min(words, key=len) – самое короткое. Оба при равенстве возвращают первое."],
    explanation_en="'Best so far' loops are max and min spelled out. With key, they compare by the rule but return the element, not the length, and they keep the first winner on ties, exactly like the strict > in the loop.",
    explanation_ru="Циклы «лучший на данный момент» – это расписанные max и min. С key они сравнивают по правилу, но возвращают элемент, а не длину, и при равенстве оставляют первого победителя – ровно как строгое > в цикле.",
)

VARIANTS = [
    dict(NAME="longest", CMP=">", FN="max", SAMPLE="['ace', 'volley', 'serve', 'return']", EXPECT="'volley'"),
    dict(NAME="shortest", CMP="<", FN="min", SAMPLE="['lake', 'sun', 'sea', 'sunrise']", EXPECT="'sun'"),
    dict(NAME="longest_name", CMP=">", FN="max", SAMPLE="['Ada', 'Pixel', 'Timmy', 'Byte']", EXPECT="'Pixel'"),
]

STARTER = '''
def @NAME@(words):
    best = words[0]
    for word in words[1:]:
        if len(word) @CMP@ len(best):
            best = word
    return best
'''

EXAMPLES = [
    {"call": "@NAME@(@SAMPLE@)", "expected": "@EXPECT@"},
]

SOLUTION = '''
def @NAME@(words):
    return @FN@(words, key=len)
'''

TESTS = '''
def test_sample(ns, check):
    check(ns["@NAME@"](@SAMPLE@), @EXPECT@, "@NAME@(@SAMPLE@), the earlier word wins a tie")

def test_single(ns, check):
    check(ns["@NAME@"](["solo"]), "solo", "a single word")

def test_key(src, ast_tools, check):
    import ast
    check(ast_tools.has_loop(src), False, "no loop left")
    calls = [n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.Call) and getattr(n.func, "id", "") in ("max", "min")]
    check(any(k.arg == "key" for c in calls for k in c.keywords), True, "max or min is called with key=")
'''
