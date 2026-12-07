META = dict(
    id="gym.str-cut.replace-by-hand", type="rewrite", order=60,
    difficulty=1, minutes=1, world="everyday",
    concepts=["replace"],
    core=["replace"],
    title="replace instead of a character loop",
    statement_en="The function rebuilds the string character by character to swap one character for another. Rewrite it with str.replace: no loop may remain.",
    hints_en=["text.replace(old, new) returns a new string with every old swapped for new."],
    hints_ru=["text.replace(old, new) возвращает новую строку, где каждое old заменено на new."],
    explanation_en="A loop that copies characters and swaps one of them is replace written by hand, plus a string built with += that Python has to grow again and again. replace also works for whole substrings, which the loop cannot do.",
    explanation_ru="Цикл, который копирует символы и подменяет один из них, – это replace, написанный руками, да ещё строка через +=, которую Python растит снова и снова. replace работает и с целыми подстроками, чего цикл не умеет.",
)

VARIANTS = [
    dict(NAME="snake", OLD=" ", NEW="_", SAMPLE="'top shorts list'", EXPECT="'top_shorts_list'"),
    dict(NAME="slashed", OLD="-", NEW="/", SAMPLE="'2026-12-07'", EXPECT="'2026/12/07'"),
    dict(NAME="semicolons", OLD=",", NEW=";", SAMPLE="'a,b,,c'", EXPECT="'a;b;;c'"),
]

STARTER = '''
def @NAME@(text):
    out = ""
    for ch in text:
        if ch == "@OLD@":
            out += "@NEW@"
        else:
            out += ch
    return out
'''

EXAMPLES = [
    {"call": "@NAME@(@SAMPLE@)", "expected": "@EXPECT@"},
]

SOLUTION = '''
def @NAME@(text):
    return text.replace("@OLD@", "@NEW@")
'''

TESTS = '''
def test_sample(ns, check):
    check(ns["@NAME@"](@SAMPLE@), @EXPECT@, "@NAME@(@SAMPLE@)")

def test_nothing_to_replace(ns, check):
    check((ns["@NAME@"](""), ns["@NAME@"]("abc")), ("", "abc"), "an empty text and nothing to replace")

def test_replace(src, ast_tools, check):
    check(ast_tools.has_loop(src), False, "no loop left")
    check(ast_tools.count_calls(src, "replace"), 1, "replace does the swap")
'''
