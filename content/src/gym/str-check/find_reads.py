META = dict(
    id="gym.str-check.find-reads", type="predict", order=50,
    difficulty=1, minutes=1, world="neutral",
    concepts=["find-in"],
    core=["find"],
    title="Read find and in",
    statement_en="Write what this code prints, one line per print. Indexes start at 0.",
    hints_en=["find returns the index of the first match or -1; the second argument is where the search starts; in gives True or False."],
    hints_ru=["find возвращает индекс первого совпадения или -1; второй аргумент – откуда начинать поиск; in даёт True или False."],
    explanation_en="find answers 'where', in answers 'whether'. find(x, start) skips everything before start, which is how you find the second occurrence: search again from the first index plus one.",
    explanation_ru="find отвечает «где», in – «есть ли». find(x, start) пропускает всё до start, и так ищут второе вхождение: снова ищут от первого индекса плюс один.",
)

VARIANTS = [
    dict(TEXT="banana", A="an", B="x", START="2"),
    dict(TEXT="Pixel the cat", A="the", B="dog", START="7"),
    dict(TEXT="2026-12-07", A="-", B="/", START="5"),
]

SNIPPET = '''
text = "@TEXT@"
print(text.find("@A@"), text.find("@B@"))
print("@A@" in text, "@B@" in text)
print(text.find("@A@", @START@))
'''
