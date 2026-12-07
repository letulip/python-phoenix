META = dict(
    id="gym.deque-heapq.heap-reads", type="predict", order=60,
    difficulty=1, minutes=1, world="neutral",
    concepts=["heapq"],
    core=["heapq"],
    title="Read nlargest and nsmallest",
    statement_en="Write what this code prints, one line per print.",
    hints_en=["nlargest returns the biggest first, nsmallest the smallest first; key works like in sorted, and ties keep their original order."],
    hints_ru=["nlargest возвращает начиная с наибольшего, nsmallest – с наименьшего; key работает как в sorted, а равные сохраняют исходный порядок."],
    explanation_en="nlargest(k, xs) gives the same list as sorted(xs, reverse=True)[:k], nsmallest(k, xs) the same as sorted(xs)[:k], with key= for 'largest by what'. Only the cost differs.",
    explanation_ru="nlargest(k, xs) даёт тот же список, что sorted(xs, reverse=True)[:k], nsmallest(k, xs) – что sorted(xs)[:k], а key= задаёт «наибольший по чему». Отличается только цена.",
)

VARIANTS = [
    dict(NUMS="5, 1, 9, 3", WORDS="'fig', 'apple', 'kiwi'"),
    dict(NUMS="-2, -7, 4", WORDS="'aa', 'b', 'cc'"),
    dict(NUMS="1, 1, 2", WORDS="'one'"),
]

SNIPPET = '''
import heapq
nums = [@NUMS@]
print(heapq.nlargest(2, nums))
print(heapq.nsmallest(2, nums))
words = [@WORDS@]
print(heapq.nlargest(1, words, key=len))
'''
