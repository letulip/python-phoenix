META = dict(
    id="gym.deque-heapq.deque-reads", type="predict", order=30,
    difficulty=2, minutes=2, world="neutral",
    concepts=["deque"],
    core=["deque"],
    title="Both ends of a deque",
    statement_en="Write what this code prints, one line per print. A full deque drops an item from the opposite end when you add one.",
    hints_en=["append adds on the right and pushes out the leftmost item when full; appendleft adds on the left and pushes out the rightmost; popleft and pop take from the two ends."],
    hints_ru=["append добавляет справа и выталкивает самый левый, если полно; appendleft добавляет слева и выталкивает самый правый; popleft и pop берут с двух концов."],
    explanation_en="A bounded deque keeps the side you add to and drops the other end. Reading it as two stacks back to back makes every step predictable.",
    explanation_ru="Ограниченный deque сохраняет сторону, куда добавляешь, и сбрасывает противоположный конец. Если читать его как два стека спина к спине, каждый шаг предсказуем.",
)

VARIANTS = [
    dict(ITEMS="1, 2, 3", MAX="3", X="4", Y="0"),
    dict(ITEMS="'a', 'b'", MAX="4", X="'c'", Y="'z'"),
    dict(ITEMS="5", MAX="2", X="6", Y="4"),
]

SNIPPET = '''
from collections import deque
d = deque([@ITEMS@], maxlen=@MAX@)
d.append(@X@)
d.appendleft(@Y@)
print(list(d))
print(d.popleft(), d.pop())
print(list(d))
'''
