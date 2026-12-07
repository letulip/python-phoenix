META = dict(
    id="gym.counter-defaultdict.counter-count", type="rewrite", order=10,
    difficulty=1, minutes=1, world="shorts",
    concepts=["counter"],
    core=["counter"],
    title="Counter instead of a counting loop",
    statement_en="The function counts items with a dict and get(item, 0) + 1. Rewrite it with collections.Counter: no loop may remain.",
    hints_en=["from collections import Counter, then return Counter(items): it is a dict, so it compares equal to the counts dict."],
    hints_ru=["from collections import Counter, затем return Counter(items): это словарь, поэтому он равен словарю подсчётов."],
    explanation_en="Counter is the counting loop with a name. It is a dict subclass, so everything that worked on the counts still works, and it adds most_common, arithmetic between counters and a 0 for missing keys.",
    explanation_ru="Counter – это цикл подсчёта с именем. Он наследник dict, поэтому всё, что работало с подсчётами, работает и дальше, а сверху добавляет most_common, арифметику счётчиков и 0 для отсутствующих ключей.",
)

VARIANTS = [
    dict(NAME="count_words", ARG="words", SAMPLE="['a', 'b', 'a']", EXPECT="{'a': 2, 'b': 1}"),
    dict(NAME="tally_tags", ARG="tags", SAMPLE="['#lake', '#lake', '#sun']", EXPECT="{'#lake': 2, '#sun': 1}"),
    dict(NAME="count_votes", ARG="votes", SAMPLE="['rope', 'map', 'rope', 'rope']", EXPECT="{'rope': 3, 'map': 1}"),
]

STARTER = '''
def @NAME@(@ARG@):
    counts = {}
    for item in @ARG@:
        counts[item] = counts.get(item, 0) + 1
    return counts
'''

EXAMPLES = [
    {"call": "@NAME@(@SAMPLE@)", "expected": "@EXPECT@"},
]

SOLUTION = '''
from collections import Counter

def @NAME@(@ARG@):
    return Counter(@ARG@)
'''

TESTS = '''
def test_sample(ns, check):
    check(dict(ns["@NAME@"](@SAMPLE@)), @EXPECT@, "@NAME@(@SAMPLE@)")

def test_empty(ns, check):
    check(dict(ns["@NAME@"]([])), {}, "@NAME@([])")

def test_counter(src, ast_tools, check):
    check(ast_tools.has_loop(src), False, "no loop left")
    check(ast_tools.uses_name(src, "Counter"), True, "Counter does the counting")
'''
