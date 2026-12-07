META = dict(
    id="gym.lists.pop-reads", type="predict", order=50,
    difficulty=2, minutes=1, world="neutral",
    concepts=["list-methods"],
    core=["pop"],
    title="Read three pops",
    statement_en="Write what this code prints, one line per print. print shows a string without quotes and a list with them.",
    hints_en=["pop() takes the last item, pop(0) the first, pop(1) the item that is at index 1 at that moment, after the earlier pops."],
    hints_ru=["pop() берёт последний элемент, pop(0) – первый, pop(1) – тот, что стоит на индексе 1 в этот момент, после прошлых pop."],
    explanation_en="Every pop shifts what the indexes mean for the next call, so read them in order. pop returns the item, which is why it is printed, and the list keeps shrinking.",
    explanation_ru="Каждый pop сдвигает смысл индексов для следующего вызова, поэтому читай их по порядку. pop возвращает элемент, поэтому он и печатается, а список всё уменьшается.",
)

VARIANTS = [
    dict(ITEMS="'a', 'b', 'c', 'd', 'e'"),
    dict(ITEMS="10, 20, 30, 40"),
    dict(ITEMS="'x', 'y', 'z', 'w'"),
]

SNIPPET = '''
queue = [@ITEMS@]
print(queue.pop())
print(queue.pop(0))
print(queue.pop(1))
print(queue)
'''
