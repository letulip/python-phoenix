META = dict(
    id="gym.str-cut.replace-reads", type="predict", order=70,
    difficulty=1, minutes=1, world="neutral",
    concepts=["replace"],
    core=["replace"],
    title="Read four replaces",
    statement_en="Write what this code prints, one line per print.",
    hints_en=["replace swaps every occurrence; a third argument limits the count; replacing with '' deletes; the original string never changes."],
    hints_ru=["replace меняет все вхождения; третий аргумент ограничивает число замен; замена на '' удаляет; исходная строка никогда не меняется."],
    explanation_en="replace scans left to right and never overlaps its matches, and it returns a new string: text itself is untouched on the last line, because strings are immutable.",
    explanation_ru="replace идёт слева направо и не перекрывает совпадения, а возвращает новую строку: в последней строке text не изменился, потому что строки неизменяемы.",
)

VARIANTS = [
    dict(TEXT="ha-ha-ha", A="ha", B="ho"),
    dict(TEXT="2026.12.07", A=".", B="-"),
    dict(TEXT="banana", A="an", B="AN"),
]

SNIPPET = '''
text = "@TEXT@"
print(text.replace("@A@", "@B@"))
print(text.replace("@A@", "@B@", 1))
print(text.replace("@A@", ""))
print(text)
'''
