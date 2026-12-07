META = dict(
    id="gym.counter-defaultdict.most-common", type="cloze", order=20,
    difficulty=1, minutes=1, world="game",
    concepts=["counter"],
    core=["counter"],
    title="The vote winner",
    statement_en="Fill in the two blanks: top holds the leading (option, votes) pairs, winner the name of the first one.",
    hints_en=["most_common(n) returns a list of (item, count) pairs, biggest first; the name is the first element of the first pair."],
    hints_ru=["most_common(n) возвращает список пар (элемент, число), начиная с наибольших; имя – первый элемент первой пары."],
    explanation_en="most_common(n) is 'sort by count, take n' in one call; equal counts keep the order in which the items first appeared. Each entry is a pair, so top[0][0] is the winner's name and top[0][1] its votes.",
    explanation_ru="most_common(n) – это «отсортировать по числу и взять n» одним вызовом; равные числа сохраняют порядок первого появления. Каждый элемент – пара, поэтому top[0][0] – имя победителя, а top[0][1] – его голоса.",
)

VARIANTS = [
    dict(VOTES="'rope', 'map', 'rope', 'lamp', 'rope', 'map'", N="2", TOP="[('rope', 3), ('map', 2)]", WINNER="'rope'"),
    dict(VOTES="'BTC', 'ETH', 'ETH'", N="1", TOP="[('ETH', 2)]", WINNER="'ETH'"),
    dict(VOTES="'ann', 'bob', 'cid', 'bob'", N="3", TOP="[('bob', 2), ('ann', 1), ('cid', 1)]", WINNER="'bob'"),
]

STARTER = '''
from collections import Counter

votes = [@VOTES@]
top = Counter(votes).___(@N@)
winner = top[0][___]
'''

SOLUTION = '''
from collections import Counter

votes = [@VOTES@]
top = Counter(votes).most_common(@N@)
winner = top[0][0]
'''

TESTS = '''
def test_top(ns, check):
    check(ns["top"], @TOP@, "top")

def test_winner(ns, check):
    check(ns["winner"], @WINNER@, "winner")
'''
