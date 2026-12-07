META = dict(
    id="gym.str-cut.trim-by-hand", type="rewrite", order=40,
    difficulty=1, minutes=2, world="shorts",
    concepts=["strip"],
    core=["strip"],
    title="Trim without the two while loops",
    statement_en="The function walks in from both ends to drop one kind of edge character. Rewrite it with str.strip: no while loop may remain. Characters in the middle must stay.",
    hints_en=["strip() with no argument removes whitespace; strip('#') removes that character from both ends, never from the middle."],
    hints_ru=["strip() без аргумента убирает пробельные символы; strip('#') убирает этот символ с обоих концов и никогда из середины."],
    explanation_en="Two index-walking loops with two conditions each are strip with its argument spelled out. strip takes a set of characters, so strip('#*') would drop both kinds from the edges, still leaving the middle alone.",
    explanation_ru="Два цикла с индексами и по два условия в каждом – это strip с расписанным аргументом. strip принимает набор символов, поэтому strip('#*') снял бы с краёв оба вида, по-прежнему не трогая середину.",
)

VARIANTS = [
    dict(NAME="trim", CH=" ", ARG="", SAMPLE="'   hello  '", EXPECT="'hello'", INNER_IN="'  a b '", INNER_OUT="'a b'"),
    dict(NAME="untag", CH="#", ARG="'#'", SAMPLE="'##lake##'", EXPECT="'lake'", INNER_IN="'#a#b#'", INNER_OUT="'a#b'"),
    dict(NAME="unstar", CH="*", ARG="'*'", SAMPLE="'**bold*'", EXPECT="'bold'", INNER_IN="'*x*y*'", INNER_OUT="'x*y'"),
]

STARTER = '''
def @NAME@(text):
    start = 0
    while start < len(text) and text[start] == "@CH@":
        start += 1
    end = len(text)
    while end > start and text[end - 1] == "@CH@":
        end -= 1
    return text[start:end]
'''

EXAMPLES = [
    {"call": "@NAME@(@SAMPLE@)", "expected": "@EXPECT@"},
]

SOLUTION = '''
def @NAME@(text):
    return text.strip(@ARG@)
'''

TESTS = '''
def test_sample(ns, check):
    check(ns["@NAME@"](@SAMPLE@), @EXPECT@, "@NAME@(@SAMPLE@)")

def test_inner_kept(ns, check):
    check(ns["@NAME@"](@INNER_IN@), @INNER_OUT@, "the middle stays as it is")

def test_only_edge_chars(ns, check):
    check((ns["@NAME@"]("@CH@@CH@@CH@"), ns["@NAME@"]("")), ("", ""), "only edge characters, and nothing at all")

def test_strip(src, ast_tools, check):
    check(ast_tools.has_while(src), False, "no while loop left")
    check(ast_tools.count_calls(src, "strip"), 1, "strip does the trimming")
'''
