META = dict(
    id="gym.lists.append-extend-reads", type="predict", order=10,
    difficulty=1, minutes=1, world="neutral",
    concepts=["list-methods"],
    core=["append", "extend"],
    title="append or extend",
    statement_en="Write what this code prints, one line per print.",
    hints_en=["append puts its argument in as one item, even when that argument is a list; extend adds the items of its argument one by one."],
    hints_ru=["append кладёт аргумент как один элемент, даже если это список; extend добавляет элементы аргумента по одному."],
    explanation_en="a.append(b) nests b inside a; c.extend(b) splices b's items in. Both mutate in place and return None, which is why their lengths differ by the size of b minus one.",
    explanation_ru="a.append(b) вкладывает b внутрь a; c.extend(b) вклеивает элементы b. Оба меняют список на месте и возвращают None, поэтому длины различаются на размер b минус один.",
)

VARIANTS = [
    dict(A="1, 2", B="3, 4"),
    dict(A="'rope'", B="'lamp', 'map'"),
    dict(A="", B="0"),
]

SNIPPET = '''
a = [@A@]
b = [@B@]
a.append(b)
print(a)
c = [@A@]
c.extend(b)
print(c)
print(len(a), len(c))
'''
