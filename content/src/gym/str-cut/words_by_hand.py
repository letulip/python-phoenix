META = dict(
    id="gym.str-cut.words-by-hand", type="rewrite", order=30,
    difficulty=1, minutes=1, world="game",
    concepts=["split-join"],
    core=["split"],
    title="Words without the character loop",
    statement_en="The function cuts a text into words separated by one or more spaces, one character at a time. Rewrite it with str.split: no loop may remain.",
    hints_en=["split() with no argument already treats any run of spaces as one separator and ignores spaces at the edges."],
    hints_ru=["split() без аргумента уже считает любую серию пробелов одним разделителем и игнорирует пробелы по краям."],
    explanation_en="Fourteen lines of state (current word, flushing at a space, flushing at the end) are what split() does in C. The hand-made version is also where bugs live: forget the final flush and the last word disappears.",
    explanation_ru="Четырнадцать строк состояния (текущее слово, сброс на пробеле, сброс в конце) – это то, что split() делает на C. Ручная версия – ещё и место для багов: забудь сброс в конце, и пропадёт последнее слово.",
)

VARIANTS = [
    dict(NAME="words", SAMPLE="'  pixel   the cat '", EXPECT="['pixel', 'the', 'cat']"),
    dict(NAME="tags", SAMPLE="'lake sunrise  drone'", EXPECT="['lake', 'sunrise', 'drone']"),
    dict(NAME="tokens", SAMPLE="'buy  0.5   btc'", EXPECT="['buy', '0.5', 'btc']"),
]

STARTER = '''
def @NAME@(text):
    result = []
    current = ""
    for ch in text:
        if ch == " ":
            if current:
                result.append(current)
            current = ""
        else:
            current += ch
    if current:
        result.append(current)
    return result
'''

EXAMPLES = [
    {"call": "@NAME@(@SAMPLE@)", "expected": "@EXPECT@"},
]

SOLUTION = '''
def @NAME@(text):
    return text.split()
'''

TESTS = '''
def test_sample(ns, check):
    check(ns["@NAME@"](@SAMPLE@), @EXPECT@, "@NAME@(@SAMPLE@)")

def test_edges(ns, check):
    check((ns["@NAME@"](""), ns["@NAME@"]("   "), ns["@NAME@"]("one")), ([], [], ["one"]), "empty, only spaces, one word")

def test_split(src, ast_tools, check):
    check(ast_tools.has_loop(src), False, "no loop left")
    check(ast_tools.count_calls(src, "split"), 1, "split does the cutting")
'''
