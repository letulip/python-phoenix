META = dict(
    id="gym.fstrings.repr-fstring", type="predict", order=40,
    difficulty=2, minutes=2, world="game",
    concepts=["format-spec", "f-string"],
    core=["fstring-spec"],
    title="Zeros, repr and the = trick",
    statement_en="Write what this code prints, one line per print. The pipes show where each field ends.",
    hints_en=["03d pads an int with zeros to 3 digits; !r prints the repr, quotes included; >5 and <5 pad to 5; {name=} prints the name, an equals sign and the repr."],
    hints_ru=["03d дополняет int нулями до 3 цифр; !r печатает repr вместе с кавычками; >5 и <5 дополняют до 5; {name=} печатает имя, знак равенства и repr."],
    explanation_en="!r and = are the debugging pair: !r shows exactly what the value is, quotes and all, and {x=} saves typing the name twice when you print a variable to look at it.",
    explanation_ru="!r и = – отладочная пара: !r показывает, что именно лежит в значении, вместе с кавычками, а {x=} избавляет от повторного набора имени, когда печатаешь переменную, чтобы на неё посмотреть.",
)

VARIANTS = [
    dict(NAME="Ada", COUNT="7"),
    dict(NAME="Pixel", COUNT="42"),
    dict(NAME="Byte", COUNT="1234"),
]

SNIPPET = '''
name = "@NAME@"
count = @COUNT@
print(f"{name} has {count:03d} items")
print(f"{name!r} | {count:>5} | {count:<5}|")
print(f"{name=}")
'''
