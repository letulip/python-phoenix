META = dict(
    id="gym.str-cut.parse-setting", type="cloze", order=20,
    difficulty=2, minutes=2, world="shorts",
    concepts=["split-join", "strip"],
    core=["split", "strip"],
    title="Parse key = value",
    statement_en="Fill in the four blanks: cut the line at the first '=' only, then trim the spaces around the key and the value.",
    hints_en=["split('=', 1) cuts once, so an '=' inside the value survives; strip() removes the spaces at both ends of each part."],
    hints_ru=["split('=', 1) режет один раз, поэтому '=' внутри значения уцелеет; strip() убирает пробелы с обоих концов каждой части."],
    explanation_en="maxsplit=1 is what makes 'url=https://a.b/?x=1' parse correctly: without it the value would be cut into pieces and the two-name unpacking would raise ValueError. strip on each part makes the format forgiving about spaces.",
    explanation_ru="maxsplit=1 и делает разбор 'url=https://a.b/?x=1' верным: без него значение разрежется на куски, а распаковка в два имени упадёт с ValueError. strip на каждой части делает формат терпимым к пробелам.",
)

VARIANTS = [
    dict(LINE=" volume = 7 ", KEY="volume", VALUE="7", TRICKY="url=https://a.b/?x=1", TKEY="url", TVALUE="https://a.b/?x=1"),
    dict(LINE="fps=60", KEY="fps", VALUE="60", TRICKY=" query = a=b ", TKEY="query", TVALUE="a=b"),
    dict(LINE="  mic =  on", KEY="mic", VALUE="on", TRICKY="formula = x==y", TKEY="formula", TVALUE="x==y"),
]

STARTER = '''
def parse(line):
    """'key = value' -> ('key', 'value'); spaces around both parts go, '=' may appear in the value."""
    key, value = line.___("=", ___)
    return key.___(), value.___()
'''

SOLUTION = '''
def parse(line):
    """'key = value' -> ('key', 'value'); spaces around both parts go, '=' may appear in the value."""
    key, value = line.split("=", 1)
    return key.strip(), value.strip()
'''

TESTS = '''
def test_simple(ns, check):
    check(ns["parse"]("@LINE@"), ("@KEY@", "@VALUE@"), "parse('@LINE@')")

def test_equals_in_value(ns, check):
    check(ns["parse"]("@TRICKY@"), ("@TKEY@", "@TVALUE@"), "an '=' inside the value stays")
'''
