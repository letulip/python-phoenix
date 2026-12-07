META = dict(
    id="gym.deque-heapq.heap-cloze", type="cloze", order=50,
    difficulty=1, minutes=1, world="everyday",
    concepts=["heapq"],
    core=["heapq"],
    title="A priority queue",
    statement_en="Fill in the two heapq functions: push every (priority, name) task on the heap, then take out the most urgent one, the smallest priority.",
    hints_en=["heappush(heap, item) adds and keeps the heap order; heappop(heap) removes and returns the smallest item."],
    hints_ru=["heappush(heap, item) добавляет и сохраняет порядок кучи; heappop(heap) удаляет и возвращает наименьший элемент."],
    explanation_en="A heap is a plain list kept in heap order by heappush and heappop, so heap[0] is always the smallest. Tuples compare by their first item, then the second, which is why (priority, name) works as a task.",
    explanation_ru="Куча – обычный список, который heappush и heappop держат в порядке кучи, поэтому heap[0] всегда наименьший. Кортежи сравниваются по первому элементу, потом по второму, поэтому (priority, name) годится как задача.",
)

VARIANTS = [
    dict(TASKS="(3, 'mail'), (1, 'deploy'), (2, 'review')", FIRST="(1, 'deploy')", NEXT="(2, 'review')", REST="2"),
    dict(TASKS="(5, 'b'), (5, 'a')", FIRST="(5, 'a')", NEXT="(5, 'b')", REST="1"),
    dict(TASKS="(9, 'nap'), (0, 'fire'), (4, 'lunch'), (7, 'gym')", FIRST="(0, 'fire')", NEXT="(4, 'lunch')", REST="3"),
]

STARTER = '''
import heapq

heap = []
for task in [@TASKS@]:      # (priority, name): the smaller priority goes first
    heapq.___(heap, task)
first = heapq.___(heap)
'''

SOLUTION = '''
import heapq

heap = []
for task in [@TASKS@]:
    heapq.heappush(heap, task)
first = heapq.heappop(heap)
'''

TESTS = '''
def test_first(ns, check):
    check(ns["first"], @FIRST@, "the most urgent task")

def test_rest(ns, check):
    check((len(ns["heap"]), ns["heap"][0]), (@REST@, @NEXT@), "what is left and what comes next")
'''
