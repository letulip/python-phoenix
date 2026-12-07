META = dict(
    id="gym.counter-defaultdict.counter-reads", type="predict", order=30,
    difficulty=2, minutes=2, world="neutral",
    concepts=["counter"],
    core=["counter"],
    title="Read a Counter",
    statement_en="Write what this code prints, one line per print. A list of pairs prints as [('a', 3), ...].",
    hints_en=["Counter of a string counts its characters; a missing key reads as 0; sum of the values is the length of the string, len(c) the number of distinct characters."],
    hints_ru=["Counter от строки считает её символы; отсутствующий ключ читается как 0; сумма значений – длина строки, len(c) – число разных символов."],
    explanation_en="A Counter never raises KeyError: c['z'] is 0 and does not add 'z'. most_common sorts by count and keeps first-seen order among ties, so the output is deterministic.",
    explanation_ru="Counter никогда не бросает KeyError: c['z'] равно 0 и не добавляет 'z'. most_common сортирует по числу и при равенстве сохраняет порядок первого появления, поэтому вывод детерминирован.",
)

VARIANTS = [
    dict(WORD="banana", MISSING="z", CH="a"),
    dict(WORD="mississippi", MISSING="x", CH="s"),
    dict(WORD="aabbbc", MISSING="d", CH="b"),
]

SNIPPET = '''
from collections import Counter
c = Counter("@WORD@")
print(c.most_common(2))
print(c["@MISSING@"], c["@CH@"])
print(sum(c.values()), len(c))
'''
