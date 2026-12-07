META = dict(
    id="gym.builtins.isinstance-number", type="rewrite", order=40,
    difficulty=2, minutes=2, world="bybit",
    concepts=["isinstance"],
    core=["isinstance"],
    title="isinstance instead of type() ==",
    statement_en="The function compares type(value) with int and float. Rewrite it with isinstance and a tuple of types: no type() call may remain. Behaviour must not change: True and False are not numbers here, although bool is a subclass of int.",
    hints_en=["isinstance(value, (int, float)) checks both types at once. It also accepts True, because bool is a subclass of int, so add: and not isinstance(value, bool)."],
    hints_ru=["isinstance(value, (int, float)) проверяет оба типа сразу. Он принимает и True, потому что bool – наследник int, поэтому добавь: and not isinstance(value, bool)."],
    explanation_en="type(x) == int ignores subclasses, isinstance respects them, which is usually what you want, and it takes a tuple of types. The one subclass that bites is bool: isinstance(True, int) is True, so exclude it explicitly when booleans are not numbers.",
    explanation_ru="type(x) == int не видит наследников, isinstance их учитывает, а это обычно и нужно, и принимает кортеж типов. Кусается один наследник – bool: isinstance(True, int) истинно, поэтому исключай его явно, когда булевы значения не числа.",
)

VARIANTS = [
    dict(NAME="is_number", YES="3, 2.5, -7", NO="'3', None, True"),
    dict(NAME="is_amount", YES="0, 0.01, 68000", NO="'68000', [], False"),
    dict(NAME="is_score", YES="15, 30.0, 40", NO="'love', (15,), True"),
]

STARTER = '''
def @NAME@(value):
    return type(value) == int or type(value) == float
'''

SOLUTION = '''
def @NAME@(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)
'''

TESTS = '''
def test_numbers(ns, check):
    check([ns["@NAME@"](v) for v in (@YES@)], [True, True, True], "numbers")

def test_not_numbers(ns, check):
    check([ns["@NAME@"](v) for v in (@NO@)], [False, False, False], "not numbers (a bool is not a number here)")

def test_isinstance(src, ast_tools, check):
    check(ast_tools.count_calls(src, "type"), 0, "no type() left")
    check(ast_tools.count_calls(src, "isinstance") >= 1, True, "isinstance is used")
'''
