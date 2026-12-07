META = dict(
    id="gym.deque-heapq.last-n", type="cloze", order=20,
    difficulty=1, minutes=1, world="bybit",
    concepts=["deque"],
    core=["deque"],
    title="The last three prices",
    statement_en="Fill in the two blanks so recent always holds only the last three prices.",
    hints_en=["maxlen is the size of the window; adding to the right end of a full deque drops the oldest item from the left."],
    hints_ru=["maxlen – размер окна; добавление в правый конец полного deque выбрасывает самый старый элемент слева."],
    explanation_en="deque(maxlen=3) is a sliding window for free: no slicing, no pop, the oldest item leaves on its own. It is the standard tool for 'last n events' and moving averages.",
    explanation_ru="deque(maxlen=3) – скользящее окно даром: без срезов и pop, самый старый элемент уходит сам. Это стандартный инструмент для «последних n событий» и скользящих средних.",
)

VARIANTS = [
    dict(PRICES="68000, 68100, 67950, 68200, 68150", EXPECT="[67950, 68200, 68150]"),
    dict(PRICES="1, 2", EXPECT="[1, 2]"),
    dict(PRICES="5, 4, 3, 2, 1", EXPECT="[3, 2, 1]"),
]

STARTER = '''
from collections import deque

recent = deque(maxlen=___)
for price in [@PRICES@]:
    recent.___(price)
last_three = list(recent)
'''

SOLUTION = '''
from collections import deque

recent = deque(maxlen=3)
for price in [@PRICES@]:
    recent.append(price)
last_three = list(recent)
'''

TESTS = '''
def test_last_three(ns, check):
    check(ns["last_three"], @EXPECT@, "last_three")
'''
