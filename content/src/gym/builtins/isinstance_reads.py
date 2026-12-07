META = dict(
    id="gym.builtins.isinstance-reads", type="predict", order=50,
    difficulty=1, minutes=1, world="neutral",
    concepts=["isinstance"],
    core=["isinstance"],
    title="Read six type checks",
    statement_en="Write what this code prints, one line per print: two booleans separated by a space on each line.",
    hints_en=["A tuple of types means 'any of these'. '3' is a str, 7.0 is a float, True is an int as well as a bool, and type(True) is exactly bool."],
    hints_ru=["Кортеж типов значит «любой из них». '3' – str, 7.0 – float, True – одновременно int и bool, а type(True) – ровно bool."],
    explanation_en="isinstance answers 'is it this type or a subclass', type() == answers 'is it exactly this type'. The difference shows only with subclasses, and bool under int is the one you will meet first.",
    explanation_ru="isinstance отвечает на вопрос «это этот тип или наследник», type() == – «это ровно этот тип». Разница видна только на наследниках, и bool под int – первый, кого встретишь.",
)

VARIANTS = [
    dict(A="3", B="2.5", C="'3'", D="(1, 2)"),
    dict(A="'7'", B="None", C="7", D="[]"),
    dict(A="7.0", B="0", C="''", D="{1: 2}"),
]

SNIPPET = '''
print(isinstance(@A@, int), isinstance(@B@, (int, float)))
print(isinstance(True, int), type(True) == int)
print(isinstance(@C@, str), isinstance(@D@, (list, tuple)))
'''
