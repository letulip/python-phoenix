META = dict(
    id="gym.lists.pop-last", type="rewrite", order=40,
    difficulty=1, minutes=1, world="game",
    concepts=["list-methods"],
    core=["pop"],
    title="pop instead of read and delete",
    statement_en="The function reads the last item, deletes it and returns it in three lines. Rewrite it with pop: no indexing and no del may remain.",
    hints_en=["items.pop() removes the last item and returns it in one call."],
    hints_ru=["items.pop() удаляет последний элемент и возвращает его одним вызовом."],
    explanation_en="'read, then delete' is pop. Doing it in one call also means there is no moment when the value is read but the list has not changed yet, which matters as soon as two pieces of code share the list.",
    explanation_ru="«прочитать, потом удалить» – это pop. Один вызов ещё и убирает момент, когда значение прочитано, а список ещё не изменён, а это важно, как только список делят два куска кода.",
)

VARIANTS = [
    dict(NAME="undo", ARG="history", ITEMS="'type', 'bold', 'delete'", LAST="'delete'", REST="'type', 'bold'"),
    dict(NAME="take_top", ARG="plates", ITEMS="1, 2, 3", LAST="3", REST="1, 2"),
    dict(NAME="go_back", ARG="pages", ITEMS="'home', 'map'", LAST="'map'", REST="'home'"),
]

STARTER = '''
def @NAME@(@ARG@):
    last = @ARG@[-1]
    del @ARG@[-1]
    return last
'''

SOLUTION = '''
def @NAME@(@ARG@):
    return @ARG@.pop()
'''

TESTS = '''
def test_takes_last(ns, check):
    items = [@ITEMS@]
    check(ns["@NAME@"](items), @LAST@, "returns the last item")
    check(items, [@REST@], "and removes it")

def test_pop(src, ast_tools, check):
    check(ast_tools.count_calls(src, "pop"), 1, "pop is used")
    check(ast_tools.count_nodes(src, "Delete") + ast_tools.count_nodes(src, "Subscript"), 0, "no [-1] and no del left")
'''
