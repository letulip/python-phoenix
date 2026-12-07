META = dict(
    id="gym.str-check.prefix-check", type="rewrite", order=10,
    difficulty=1, minutes=1, world="everyday",
    concepts=["str-methods", "string-slicing"],
    core=["startswith"],
    title="startswith instead of a slice",
    statement_en="The function compares the first characters of the text with a prefix through a slice and a length typed by hand. Rewrite it with startswith: no slicing may remain.",
    hints_en=["text.startswith(prefix) does the comparison without you counting the prefix's length."],
    hints_ru=["text.startswith(prefix) сравнивает, и тебе не нужно считать длину префикса."],
    explanation_en="text[:8] == 'https://' keeps two facts in sync by hand: the prefix and its length. Change one and forget the other, and the check silently lies. startswith carries only the prefix.",
    explanation_ru="text[:8] == 'https://' держит в ручной синхронизации два факта: префикс и его длину. Поменяй одно, забудь другое – и проверка молча врёт. startswith несёт только префикс.",
)

VARIANTS = [
    dict(NAME="is_secure", PREFIX="https://", N="8", YES="'https://pixel.cat'", NO="'http://pixel.cat'"),
    dict(NAME="is_comment", PREFIX="#", N="1", YES="'# todo'", NO="'x = 1  # note'"),
    dict(NAME="is_command", PREFIX="!", N="1", YES="'!help'", NO="'help!'"),
]

STARTER = '''
def @NAME@(text):
    return text[:@N@] == "@PREFIX@"
'''

EXAMPLES = [
    {"call": "@NAME@(@YES@)", "expected": "True"},
]

SOLUTION = '''
def @NAME@(text):
    return text.startswith("@PREFIX@")
'''

TESTS = '''
def test_yes_no(ns, check):
    check((ns["@NAME@"](@YES@), ns["@NAME@"](@NO@)), (True, False), "a match and a near miss")

def test_empty(ns, check):
    check(ns["@NAME@"](""), False, "an empty string")

def test_startswith(src, ast_tools, check):
    check(ast_tools.count_nodes(src, "Subscript"), 0, "no slicing left")
    check(ast_tools.count_calls(src, "startswith"), 1, "startswith is used")
'''
