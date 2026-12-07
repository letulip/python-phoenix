META = dict(
    id="gym.str-check.digits-only", type="rewrite", order=70,
    difficulty=1, minutes=1, world="bybit",
    concepts=["str-methods"],
    core=["str-tests"],
    title="isdigit instead of a digit loop",
    statement_en="The function checks character by character that a non-empty text holds only digits. Rewrite it with isdigit: no loop may remain.",
    hints_en=["text.isdigit() is True when the string is non-empty and every character is a digit."],
    hints_ru=["text.isdigit() истинно, когда строка непустая и каждый символ – цифра."],
    explanation_en="isdigit already includes the 'not empty' rule, so the special case disappears too. Mind what it does not accept: '-7' and '3.5' are not digit strings, which is why float() inside try is the tool for numbers.",
    explanation_ru="isdigit уже включает правило «не пусто», поэтому особый случай тоже исчезает. Помни, чего он не принимает: '-7' и '3.5' – не строки из цифр, поэтому для чисел инструмент – float() внутри try.",
)

VARIANTS = [
    dict(NAME="is_pin", YES="'0042'", NO="'42a'"),
    dict(NAME="is_year", YES="'2026'", NO="'20 26'"),
    dict(NAME="all_digits", YES="'7'", NO="'-7'"),
]

STARTER = '''
def @NAME@(text):
    if not text:
        return False
    for ch in text:
        if ch not in "0123456789":
            return False
    return True
'''

EXAMPLES = [
    {"call": "@NAME@(@YES@)", "expected": "True"},
]

SOLUTION = '''
def @NAME@(text):
    return text.isdigit()
'''

TESTS = '''
def test_yes_no(ns, check):
    check((ns["@NAME@"](@YES@), ns["@NAME@"](@NO@)), (True, False), "only digits, and not only digits")

def test_empty(ns, check):
    check(ns["@NAME@"](""), False, "an empty string")

def test_isdigit(src, ast_tools, check):
    check(ast_tools.has_loop(src), False, "no loop left")
    check(ast_tools.count_calls(src, "isdigit"), 1, "isdigit answers the question")
'''
