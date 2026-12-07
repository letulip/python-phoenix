META = dict(
    id="gym.fstrings.round-to-spec", type="rewrite", order=30,
    difficulty=2, minutes=2, world="everyday",
    concepts=["format-spec", "f-string"],
    core=["fstring-spec"],
    title="Two decimals without padding by hand",
    statement_en="The function turns an amount into a label with exactly two decimals through round, str and two ifs that patch missing zeros. Rewrite it as one f-string with a format spec: no round(), no str() and no if may remain.",
    hints_en=["The whole body is one f-string: the currency sign, then {value:.2f}."],
    hints_ru=["Всё тело – одна f-строка: знак валюты, затем {value:.2f}."],
    explanation_en=".2f always produces exactly two decimals, rounding as needed, so the patching of '3' into '3.00' and '2.5' into '2.50' disappears. str(round(...)) is also how 1e16 turns into '1e+16': the spec never switches to scientific notation.",
    explanation_ru=".2f всегда даёт ровно два знака и округляет, поэтому латание '3' в '3.00' и '2.5' в '2.50' исчезает. str(round(...)) – ещё и путь, которым 1e16 превращается в '1e+16': спецификатор никогда не переходит на экспоненту.",
)

VARIANTS = [
    dict(NAME="money", SIGN="$"),
    dict(NAME="euros", SIGN="€"),
    dict(NAME="price_label", SIGN="£"),
]

STARTER = '''
def @NAME@(value):
    text = str(round(value, 2))
    if "." not in text:
        text += ".00"
    elif len(text.split(".")[1]) == 1:
        text += "0"
    return "@SIGN@" + text
'''

EXAMPLES = [
    {"call": "@NAME@(2.5)", "expected": "'@SIGN@2.50'"},
]

SOLUTION = '''
def @NAME@(value):
    return f"@SIGN@{value:.2f}"
'''

TESTS = '''
def test_values(ns, check):
    f = ns["@NAME@"]
    check([f(2.5), f(3), f(0.125), f(-1.5), f(10.999)],
          ["@SIGN@2.50", "@SIGN@3.00", "@SIGN@0.12", "@SIGN@-1.50", "@SIGN@11.00"], "five amounts")

def test_format_spec(src, ast_tools, check):
    check(ast_tools.count_fstrings(src) >= 1, True, "an f-string is used")
    check(ast_tools.count_calls(src, "round") + ast_tools.count_calls(src, "str"), 0, "no round() or str() left")
    check(ast_tools.count_nodes(src, "If"), 0, "no padding by hand")
'''
