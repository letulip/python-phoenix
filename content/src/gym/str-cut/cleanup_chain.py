META = dict(
    id="gym.str-cut.cleanup-chain", type="retype", order=80,
    difficulty=1, minutes=2, world="shorts",
    concepts=["strip", "str-case", "replace", "split-join"],
    core=["strip", "case", "replace", "split", "join"],
    title="One cleanup chain",
    statement_en="Retype the snippet by hand: a chain of string methods, then split and join. Each method returns a new string, so the chain reads left to right.",
    hints_en=["strip first, then lower, then the replaces; split() with no argument also swallows the double spaces the replace leaves."],
    hints_ru=["Сначала strip, потом lower, потом замены; split() без аргумента заодно проглатывает двойные пробелы, которые оставляет replace."],
    explanation_en="This is the everyday shape of text cleanup: trim, normalise case, drop or swap symbols, cut into words, glue back. Each step is one method, and the order matters only where one step creates work for the next.",
    explanation_ru="Это будничная форма чистки текста: обрезать, привести регистр, убрать или заменить символы, разрезать на слова, склеить обратно. Каждый шаг – один метод, а порядок важен только там, где шаг готовит работу следующему.",
)

VARIANTS = [
    dict(RAW="  Hello, World!  ", WORDS="['hello', 'world']", SLUG="hello-world"),
    dict(RAW="Emerald Lake, Sunrise!", WORDS="['emerald', 'lake', 'sunrise']", SLUG="emerald-lake-sunrise"),
    dict(RAW="  GAME,SET,MATCH!!  ", WORDS="['game', 'set', 'match']", SLUG="game-set-match"),
]

MODEL = '''
raw = "@RAW@"
clean = raw.strip().lower().replace(",", " ").replace("!", "")
words = clean.split()
slug = "-".join(words)
'''

STARTER = ""

TESTS = '''
def test_words(ns, check):
    check(ns["words"], @WORDS@, "words")

def test_slug(ns, check):
    check(ns["slug"], "@SLUG@", "slug")
'''
