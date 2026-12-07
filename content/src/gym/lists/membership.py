META = dict(
    id="gym.lists.membership", type="rewrite", order=80,
    difficulty=1, minutes=1, world="game",
    concepts=["in-operator"],
    core=["in"],
    title="in instead of a found flag",
    statement_en="The function searches with a loop and a found flag. Rewrite it with the in operator: no loop may remain.",
    hints_en=["target in items is True when any item equals target."],
    hints_ru=["target in items истинно, если какой-то элемент равен target."],
    explanation_en="A loop that sets found = True is 'in' spelled out, and this one even keeps scanning after the hit. 'in' stops at the first match and works on lists, tuples, strings, sets and dict keys alike.",
    explanation_ru="Цикл, который ставит found = True, – это расписанный in, а этот ещё и продолжает искать после находки. in останавливается на первом совпадении и одинаково работает со списками, кортежами, строками, множествами и ключами словаря.",
)

VARIANTS = [
    dict(NAME="is_invited", ARG="guests", YES="['Ada', 'Bob'], 'Bob'", NO="['Ada'], 'ada'"),
    dict(NAME="has_coin", ARG="wallet", YES="('BTC', 'ETH'), 'ETH'", NO="(), 'BTC'"),
    dict(NAME="on_board", ARG="crew", YES="['Pixel'], 'Pixel'", NO="['Pixel'], 'Byte'"),
]

STARTER = '''
def @NAME@(@ARG@, target):
    found = False
    for item in @ARG@:
        if item == target:
            found = True
    return found
'''

EXAMPLES = [
    {"call": "@NAME@(@YES@)", "expected": "True"},
]

SOLUTION = '''
def @NAME@(@ARG@, target):
    return target in @ARG@
'''

TESTS = '''
def test_yes_no(ns, check):
    check((ns["@NAME@"](@YES@), ns["@NAME@"](@NO@)), (True, False), "present and absent")

def test_in(src, ast_tools, check):
    check(ast_tools.has_loop(src), False, "no loop left")
    check(ast_tools.count_nodes(src, "In"), 1, "the in operator does the search")
'''
