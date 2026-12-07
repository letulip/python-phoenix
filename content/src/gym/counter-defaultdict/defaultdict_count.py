META = dict(
    id="gym.counter-defaultdict.defaultdict-count", type="cloze", order=50,
    difficulty=1, minutes=1, world="tennis",
    concepts=["defaultdict"],
    core=["defaultdict"],
    title="Count wins with defaultdict(int)",
    statement_en="Fill in the two blanks so wins counts how many matches each player won.",
    hints_en=["int() returns 0, so defaultdict(int) starts every new player at 0; then add one to the entry."],
    hints_ru=["int() возвращает 0, поэтому defaultdict(int) начинает каждого нового игрока с 0; потом прибавь один к записи."],
    explanation_en="The factory is called with no arguments for a missing key: int() is 0, list() is [], str() is ''. That is why defaultdict(int) plus += 1 counts without any setup per key.",
    explanation_ru="Фабрика вызывается без аргументов для отсутствующего ключа: int() – 0, list() – [], str() – ''. Поэтому defaultdict(int) плюс += 1 считает без всякой подготовки для каждого ключа.",
)

VARIANTS = [
    dict(WINNERS="'Ada', 'Byte', 'Ada'", EXPECT="{'Ada': 2, 'Byte': 1}"),
    dict(WINNERS="'Pixel'", EXPECT="{'Pixel': 1}"),
    dict(WINNERS="'x', 'y', 'x', 'x'", EXPECT="{'x': 3, 'y': 1}"),
]

STARTER = '''
from collections import defaultdict

wins = defaultdict(___)
for winner in [@WINNERS@]:
    wins[winner] ___ 1
'''

SOLUTION = '''
from collections import defaultdict

wins = defaultdict(int)
for winner in [@WINNERS@]:
    wins[winner] += 1
'''

TESTS = '''
def test_wins(ns, check):
    check(dict(ns["wins"]), @EXPECT@, "wins")
'''
