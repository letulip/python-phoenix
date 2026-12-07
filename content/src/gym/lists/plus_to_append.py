META = dict(
    id="gym.lists.plus-to-append", type="rewrite", order=30,
    difficulty=2, minutes=1, world="everyday",
    concepts=["list-methods"],
    core=["append"],
    title="append changes the caller's list",
    statement_en="The function should add an item to the end of the caller's list, but list + [item] builds a new list and the caller's list stays as it was. Rewrite it with append so the caller's list grows: no + may remain, and the same list is returned.",
    hints_en=["items.append(item) changes the list in place; return items afterwards, append itself returns None."],
    hints_ru=["items.append(item) меняет список на месте; верни items после этого, сам append возвращает None."],
    explanation_en="a = a + [x] rebinds the local name to a brand-new list, so the caller never sees the item; a.append(x) mutates the object both names point to. Knowing which operations mutate is half of debugging Python.",
    explanation_ru="a = a + [x] перепривязывает локальное имя к новому списку, и вызывающий элемента не увидит; a.append(x) меняет объект, на который смотрят оба имени. Знать, какие операции меняют объект, – половина отладки в Python.",
)

VARIANTS = [
    dict(NAME="add_task", ARG="todo", START="'wash', 'cut'", ITEM="'bake'"),
    dict(NAME="push", ARG="stack", START="1, 2", ITEM="3"),
    dict(NAME="log_event", ARG="events", START="'start'", ITEM="'stop'"),
]

STARTER = '''
def @NAME@(@ARG@, item):
    @ARG@ = @ARG@ + [item]
    return @ARG@
'''

SOLUTION = '''
def @NAME@(@ARG@, item):
    @ARG@.append(item)
    return @ARG@
'''

TESTS = '''
def test_caller_list_grows(ns, check):
    items = [@START@]
    out = ns["@NAME@"](items, @ITEM@)
    check(items, [@START@, @ITEM@], "the caller's list grew")
    check(out is items, True, "the same list comes back")

def test_append(src, ast_tools, check):
    check(ast_tools.count_calls(src, "append"), 1, "append is used")
    check(ast_tools.count_nodes(src, "Add"), 0, "no + left")
'''
