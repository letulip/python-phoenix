META = dict(
    id="gym.counter-defaultdict.defaultdict-reads", type="predict", order=60,
    difficulty=2, minutes=1, world="neutral",
    concepts=["defaultdict"],
    core=["defaultdict"],
    title="Reading a key creates it",
    statement_en="Write what this code prints, one line per print. The third line of code reads a key and throws the value away.",
    hints_en=["Square brackets on a missing key call the factory and store the result; in and get do not create anything."],
    hints_ru=["Квадратные скобки на отсутствующем ключе вызывают фабрику и сохраняют результат; in и get ничего не создают."],
    explanation_en="d[key] on a defaultdict is a write as well as a read: the bare d['x'] line adds 'x'. Use 'in' or get when you only want to look, which is also why returning dict(d) to callers is safer.",
    explanation_ru="d[key] у defaultdict – это не только чтение, но и запись: голая строка d['x'] добавляет 'x'. Используй in или get, когда хочешь только посмотреть; поэтому же вызывающим безопаснее отдавать dict(d).",
)

VARIANTS = [
    dict(FACTORY="list", A="x", B="y"),
    dict(FACTORY="int", A="ann", B="ann"),
    dict(FACTORY="str", A="k", B="z"),
]

SNIPPET = '''
from collections import defaultdict
d = defaultdict(@FACTORY@)
d["@A@"]
print(dict(d))
print("@B@" in d, d.get("@B@"))
print(len(d))
'''
