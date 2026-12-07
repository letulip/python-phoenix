META = dict(
    id="gym.deque-heapq.top-k", type="rewrite", order=40,
    difficulty=1, minutes=1, world="tennis",
    concepts=["heapq"],
    core=["heapq"],
    title="heapq instead of sorting everything",
    statement_en="The function sorts the whole list to keep only k items. Rewrite it with heapq.nlargest or heapq.nsmallest: no sorted() may remain.",
    hints_en=["import heapq; heapq.nlargest(k, items) gives the k biggest, largest first; heapq.nsmallest(k, items) the k smallest, smallest first."],
    hints_ru=["import heapq; heapq.nlargest(k, items) даёт k наибольших, начиная с большего; heapq.nsmallest(k, items) – k наименьших, начиная с меньшего."],
    explanation_en="Sorting n items to keep k costs O(n log n); a heap of size k does it in O(n log k), which matters when k is small and n is huge. The answer comes back in the same order the sort gave.",
    explanation_ru="Сортировать n элементов, чтобы оставить k, стоит O(n log n); куча размера k делает это за O(n log k), и это важно, когда k мало, а n огромно. Ответ возвращается в том же порядке, что давала сортировка.",
)

VARIANTS = [
    dict(NAME="top_scores", ARG="scores", OLD="sorted(scores, reverse=True)[:k]", FN="nlargest", SAMPLE="[61, 90, 48, 75], 2", EXPECT="[90, 75]"),
    dict(NAME="cheapest_k", ARG="prices", OLD="sorted(prices)[:k]", FN="nsmallest", SAMPLE="[12, 3, 7, 9], 3", EXPECT="[3, 7, 9]"),
    dict(NAME="best_rallies", ARG="rallies", OLD="sorted(rallies, reverse=True)[:k]", FN="nlargest", SAMPLE="[12, 3, 10, 9], 1", EXPECT="[12]"),
]

STARTER = '''
def @NAME@(@ARG@, k):
    return @OLD@
'''

EXAMPLES = [
    {"call": "@NAME@(@SAMPLE@)", "expected": "@EXPECT@"},
]

SOLUTION = '''
import heapq

def @NAME@(@ARG@, k):
    return heapq.@FN@(k, @ARG@)
'''

TESTS = '''
def test_sample(ns, check):
    check(ns["@NAME@"](@SAMPLE@), @EXPECT@, "@NAME@(@SAMPLE@)")

def test_zero(ns, check):
    check(ns["@NAME@"]([1, 2], 0), [], "k = 0")

def test_heapq(src, ast_tools, check):
    check(ast_tools.count_calls(src, "sorted"), 0, "no sorted() left")
    check(ast_tools.count_calls(src, "@FN@"), 1, "heapq.@FN@ picks the k items")
'''
