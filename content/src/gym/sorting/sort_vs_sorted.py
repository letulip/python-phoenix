META = dict(
    id="gym.sorting.sort-vs-sorted", type="predict", order=20,
    difficulty=2, minutes=2, world="neutral",
    concepts=["sorted-key", "reverse-sort"],
    core=["sorted-key"],
    title="sort() returns None",
    statement_en="Write what this code prints, one line per print.",
    hints_en=["list.sort() changes the list and returns None; sorted() leaves its input alone and returns a new list; with key=len ties keep their order."],
    hints_ru=["list.sort() меняет список и возвращает None; sorted() не трогает вход и возвращает новый список; с key=len равные сохраняют порядок."],
    explanation_en="result = nums.sort() is the classic trap: the list is sorted, result is None. Use sort() when you own the list and want it changed, sorted() when you need a new one or a key on any iterable.",
    explanation_ru="result = nums.sort() – классическая ловушка: список отсортирован, а result – None. sort() – когда список твой и его надо изменить, sorted() – когда нужен новый или ключ для любого итерируемого.",
)

VARIANTS = [
    dict(NUMS="3, 1, 2", W1="ccc", W2="a", W3="bb"),
    dict(NUMS="10, -5, 7", W1="pear", W2="fig", W3="apple"),
    dict(NUMS="2, 2, 1", W1="bb", W2="aa", W3="c"),
]

SNIPPET = '''
nums = [@NUMS@]
result = nums.sort()
print(result)
print(nums)
print(sorted(nums, reverse=True))
print(sorted(["@W1@", "@W2@", "@W3@"], key=len))
'''
