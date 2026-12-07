META = dict(
    id="gym.str-check.file-kind", type="rewrite", order=20,
    difficulty=1, minutes=1, world="shorts",
    concepts=["str-methods", "str-case"],
    core=["startswith", "case"],
    title="endswith with a tuple",
    statement_en="The function checks a file name against three extensions with three endswith calls joined by or. Rewrite it as one endswith call with a tuple of suffixes: no or may remain.",
    hints_en=["endswith accepts a tuple and answers True when any of the suffixes matches: name.lower().endswith(('.a', '.b', '.c'))."],
    hints_ru=["endswith принимает кортеж и отвечает True, если подошёл любой из суффиксов: name.lower().endswith(('.a', '.b', '.c'))."],
    explanation_en="startswith and endswith both take a tuple, so a list of allowed prefixes or suffixes is one call. Lowercasing once before the check makes the capitals harmless.",
    explanation_ru="startswith и endswith оба принимают кортеж, поэтому список допустимых префиксов или суффиксов – один вызов. Приведение к нижнему регистру один раз перед проверкой обезвреживает заглавные.",
)

VARIANTS = [
    dict(NAME="is_image", A=".png", B=".jpg", C=".gif", YES="'Lake.JPG'", NO="'notes.txt'"),
    dict(NAME="is_video", A=".mp4", B=".mov", C=".webm", YES="'clip.MOV'", NO="'clip.mp3'"),
    dict(NAME="is_archive", A=".zip", B=".tar", C=".gz", YES="'mods.ZIP'", NO="'zip.txt'"),
]

STARTER = '''
def @NAME@(name):
    lower = name.lower()
    return lower.endswith("@A@") or lower.endswith("@B@") or lower.endswith("@C@")
'''

EXAMPLES = [
    {"call": "@NAME@(@YES@)", "expected": "True"},
]

SOLUTION = '''
def @NAME@(name):
    return name.lower().endswith(("@A@", "@B@", "@C@"))
'''

TESTS = '''
def test_yes_no(ns, check):
    check((ns["@NAME@"](@YES@), ns["@NAME@"](@NO@)), (True, False), "a match in capitals and a miss")

def test_one_call(src, ast_tools, check):
    check(ast_tools.count_calls(src, "endswith"), 1, "one endswith call with a tuple")
    check(ast_tools.count_nodes(src, "Or"), 0, "no chain of or")
'''
