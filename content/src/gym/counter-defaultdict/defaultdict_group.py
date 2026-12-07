META = dict(
    id="gym.counter-defaultdict.defaultdict-group", type="rewrite", order=40,
    difficulty=2, minutes=2, world="bybit",
    concepts=["defaultdict"],
    core=["defaultdict", "append"],
    title="defaultdict(list) for grouping",
    statement_en="The function groups values by key with an 'if key not in groups' check. Rewrite it with collections.defaultdict(list): no if may remain, and a plain dict comes back.",
    hints_en=["groups = defaultdict(list), then groups[key].append(value); return dict(groups) at the end."],
    hints_ru=["groups = defaultdict(list), затем groups[key].append(value); в конце верни dict(groups)."],
    explanation_en="defaultdict calls list() the first time a key is touched, so the existence check disappears. Returning dict(groups) is the senior touch: a defaultdict silently invents keys on every lookup, which callers rarely expect.",
    explanation_ru="defaultdict вызывает list() при первом обращении к ключу, поэтому проверка наличия исчезает. Вернуть dict(groups) – сеньорский штрих: defaultdict молча выдумывает ключи при каждом поиске, а вызывающие этого редко ждут.",
)

VARIANTS = [
    dict(NAME="by_symbol", SAMPLE="[('BTC', 1), ('ETH', 2), ('BTC', 3)]", EXPECT="{'BTC': [1, 3], 'ETH': [2]}"),
    dict(NAME="by_world", SAMPLE="[('game', 'Timmy'), ('tennis', 'Ada'), ('game', 'Byte')]", EXPECT="{'game': ['Timmy', 'Byte'], 'tennis': ['Ada']}"),
    dict(NAME="by_length", SAMPLE="[(3, 'map'), (4, 'rope'), (3, 'sun')]", EXPECT="{3: ['map', 'sun'], 4: ['rope']}"),
]

STARTER = '''
def @NAME@(pairs):
    groups = {}
    for key, value in pairs:
        if key not in groups:
            groups[key] = []
        groups[key].append(value)
    return groups
'''

EXAMPLES = [
    {"call": "@NAME@(@SAMPLE@)", "expected": "@EXPECT@"},
]

SOLUTION = '''
from collections import defaultdict

def @NAME@(pairs):
    groups = defaultdict(list)
    for key, value in pairs:
        groups[key].append(value)
    return dict(groups)
'''

TESTS = '''
def test_sample(ns, check):
    check(ns["@NAME@"](@SAMPLE@), @EXPECT@, "@NAME@(@SAMPLE@)")

def test_plain_dict(ns, check):
    check(type(ns["@NAME@"]([("k", 1)])), dict, "a plain dict comes back")

def test_defaultdict(src, ast_tools, check):
    check(ast_tools.count_nodes(src, "If"), 0, "no if left")
    check(ast_tools.uses_name(src, "defaultdict"), True, "defaultdict creates the lists")
'''
