META = dict(
    id="gym.str-cut.casefold-compare", type="rewrite", order=50,
    difficulty=2, minutes=1, world="everyday",
    concepts=["str-case"],
    core=["case"],
    title="casefold, not lower, for comparing",
    statement_en="The function compares two words ignoring case with lower(). That breaks on the German sharp s: 'straße' and 'STRASSE' are the same word. Rewrite the comparison with casefold(): no lower() may remain.",
    hints_en=["casefold() is lower() made for comparisons: it also maps ß to ss and a few other letters lower() leaves alone."],
    hints_ru=["casefold() – это lower(), сделанный для сравнений: он ещё превращает ß в ss и ещё несколько букв, которые lower() не трогает."],
    explanation_en="lower() is for display, casefold() is for comparison. For English text they agree, which is why the bug survives until a German or Greek name arrives; using casefold for every case-insensitive check costs nothing.",
    explanation_ru="lower() – для показа, casefold() – для сравнения. На английском они совпадают, поэтому баг живёт, пока не придёт немецкое или греческое имя; casefold в каждом сравнении без регистра ничего не стоит.",
)

VARIANTS = [
    dict(NAME="same_word", A="'STRASSE'", B="'straße'", C="'Ada'", D="'ADA'", E="'Ada'", F="'Bob'"),
    dict(NAME="same_tag", A="'MASSE'", B="'Maße'", C="'Lake'", D="'lake'", E="'lake'", F="'lane'"),
    dict(NAME="same_name", A="'FUSS'", B="'fuß'", C="'pixel'", D="'PIXEL'", E="'Byte'", F="'Bite'"),
]

STARTER = '''
def @NAME@(a, b):
    return a.lower() == b.lower()
'''

SOLUTION = '''
def @NAME@(a, b):
    return a.casefold() == b.casefold()
'''

TESTS = '''
def test_sharp_s(ns, check):
    check(ns["@NAME@"](@A@, @B@), True, "@A@ and @B@ are the same word")

def test_plain_case(ns, check):
    check((ns["@NAME@"](@C@, @D@), ns["@NAME@"](@E@, @F@)), (True, False), "plain case, and a different word")

def test_casefold(src, ast_tools, check):
    check(ast_tools.count_calls(src, "lower"), 0, "no lower() left")
    check(ast_tools.count_calls(src, "casefold") >= 1, True, "casefold is used")
'''
