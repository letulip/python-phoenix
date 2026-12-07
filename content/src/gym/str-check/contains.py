META = dict(
    id="gym.str-check.contains", type="rewrite", order=40,
    difficulty=1, minutes=1, world="game",
    concepts=["find-in", "in-operator"],
    core=["find", "in"],
    title="in instead of find() != -1",
    statement_en="The function asks whether a word occurs in a text by comparing find() with -1. Rewrite it with the in operator: no find() may remain.",
    hints_en=["word in text answers exactly 'is it there?'; find is for 'where is it?'."],
    hints_ru=["word in text отвечает ровно на «есть ли?»; find – для «где?»."],
    explanation_en="find() != -1 asks a yes/no question through a position and a magic number. 'in' asks it directly, reads as English and cannot be broken by writing > 0 instead of != -1, which misses a match at index 0.",
    explanation_ru="find() != -1 задаёт вопрос «да или нет» через позицию и магическое число. in задаёт его прямо, читается как английский и не ломается, если написать > 0 вместо != -1 и потерять совпадение на индексе 0.",
)

VARIANTS = [
    dict(NAME="mentions", YES="'Pixel the cat', 'cat'", NO="'Pixel the cat', 'dog'"),
    dict(NAME="has_tag", YES="'#lake #sunrise', '#lake'", NO="'#lake', '#sun'"),
    dict(NAME="contains", YES="'banana', 'nan'", NO="'banana', 'nab'"),
]

STARTER = '''
def @NAME@(text, word):
    return text.find(word) != -1
'''

EXAMPLES = [
    {"call": "@NAME@(@YES@)", "expected": "True"},
]

SOLUTION = '''
def @NAME@(text, word):
    return word in text
'''

TESTS = '''
def test_yes_no(ns, check):
    check((ns["@NAME@"](@YES@), ns["@NAME@"](@NO@)), (True, False), "found and not found")

def test_at_index_zero(ns, check):
    check(ns["@NAME@"]("abc", "a"), True, "a match at index 0 still counts")

def test_in(src, ast_tools, check):
    check(ast_tools.count_calls(src, "find"), 0, "no find() left")
    check(ast_tools.count_nodes(src, "In"), 1, "the in operator answers the question")
'''
