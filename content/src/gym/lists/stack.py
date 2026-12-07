META = dict(
    id="gym.lists.stack", type="cloze", order=20,
    difficulty=1, minutes=1, world="everyday",
    concepts=["list-methods", "list-index"],
    core=["append", "pop", "last-index"],
    title="A Back button is a stack",
    statement_en="Fill in the three blanks: every opened page goes on top of the stack, top looks at the current page without removing it, Back removes it and gives it back.",
    hints_en=["Push is append, peek is the index of the last item, pop() with no argument takes the last item out."],
    hints_ru=["Положить – append, подсмотреть – индекс последнего элемента, pop() без аргумента вынимает последний."],
    explanation_en="A list is a ready-made stack: append pushes, items[-1] peeks, pop() pops, all O(1) at the end. Taking from the front with pop(0) is O(n), which is what deque is for.",
    explanation_ru="Список – готовый стек: append кладёт, items[-1] подсматривает, pop() снимает, всё за O(1) в конце. Брать спереди через pop(0) – O(n), и для этого есть deque.",
)

VARIANTS = [
    dict(PAGES="'home', 'map', 'shop'", LAST="'shop'", REST="['home', 'map']"),
    dict(PAGES="'inbox', 'mail'", LAST="'mail'", REST="['inbox']"),
    dict(PAGES="1, 2, 3, 4", LAST="4", REST="[1, 2, 3]"),
]

STARTER = '''
stack = []
for page in [@PAGES@]:
    stack.___(page)        # open a page
top = stack[___]           # the page on screen, still in the stack
back = stack.___()         # press Back: remove it and get it
'''

SOLUTION = '''
stack = []
for page in [@PAGES@]:
    stack.append(page)
top = stack[-1]
back = stack.pop()
'''

TESTS = '''
def test_top_and_back(ns, check):
    check((ns["top"], ns["back"]), (@LAST@, @LAST@), "top and back are the last page")

def test_stack_after_back(ns, check):
    check(ns["stack"], @REST@, "the stack after Back")
'''
