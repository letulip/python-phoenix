META = dict(
    id="gym.deque-heapq.queue-popleft", type="rewrite", order=10,
    difficulty=2, minutes=2, world="everyday",
    concepts=["deque"],
    core=["deque"],
    title="A queue is a deque",
    statement_en="The function serves people from the front of a list with pop(0), which shifts every remaining item. Rewrite the queue with collections.deque and popleft: no pop may remain, and the waiting people still come back as a list.",
    hints_en=["queue = deque(people), then queue.popleft() takes from the front; list(queue) turns the rest back into a list."],
    hints_ru=["queue = deque(people), затем queue.popleft() берёт спереди; list(queue) превращает остаток обратно в список."],
    explanation_en="pop(0) is O(n) because a list stores items side by side and must close the gap. A deque is built for both ends, so popleft is O(1): the difference is invisible on five people and decisive on a million.",
    explanation_ru="pop(0) – O(n), потому что список хранит элементы подряд и должен закрыть дыру. deque устроен для обоих концов, поэтому popleft – O(1): на пятерых разницы не видно, на миллионе она решает всё.",
)

VARIANTS = [
    dict(NAME="serve", ARG="people", SAMPLE="['ann', 'bob', 'cid'], 2", EXPECT="(['ann', 'bob'], ['cid'])"),
    dict(NAME="board", ARG="passengers", SAMPLE="['Pixel', 'Byte'], 5", EXPECT="(['Pixel', 'Byte'], [])"),
    dict(NAME="process", ARG="orders", SAMPLE="[101, 102, 103, 104], 1", EXPECT="([101], [102, 103, 104])"),
]

STARTER = '''
def @NAME@(@ARG@, n):
    queue = list(@ARG@)
    done = []
    while queue and len(done) < n:
        done.append(queue.pop(0))
    return done, queue
'''

EXAMPLES = [
    {"call": "@NAME@(@SAMPLE@)", "expected": "@EXPECT@"},
]

SOLUTION = '''
from collections import deque

def @NAME@(@ARG@, n):
    queue = deque(@ARG@)
    done = []
    while queue and len(done) < n:
        done.append(queue.popleft())
    return done, list(queue)
'''

TESTS = '''
def test_sample(ns, check):
    check(ns["@NAME@"](@SAMPLE@), @EXPECT@, "@NAME@(@SAMPLE@)")

def test_nobody(ns, check):
    check(ns["@NAME@"]([], 3), ([], []), "an empty queue")

def test_deque(src, ast_tools, check):
    check(ast_tools.count_calls(src, "pop"), 0, "no pop(0) left")
    check(ast_tools.count_calls(src, "popleft"), 1, "popleft serves from the front")
    check(ast_tools.uses_name(src, "deque"), True, "the queue is a deque")
'''
