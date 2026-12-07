META = dict(
    id="gym.str-cut.split-reads", type="predict", order=10,
    difficulty=2, minutes=2, world="neutral",
    concepts=["split-join"],
    core=["split"],
    title="Three ways to split",
    statement_en="Write what this code prints, one list per line. Keep every space that ends up inside the quotes.",
    hints_en=["split() ignores runs of spaces and the edges; split(' ') cuts at every single space and keeps the empty pieces; split(',', 1) cuts at the first comma only."],
    hints_ru=["split() игнорирует серии пробелов и края; split(' ') режет на каждом пробеле и оставляет пустые куски; split(',', 1) режет только на первой запятой."],
    explanation_en="The argument changes the rules: without one, split treats any run of whitespace as one separator and never returns empty strings; with ' ' every space is a separator, so doubled spaces leave '' behind. maxsplit stops after that many cuts.",
    explanation_ru="Аргумент меняет правила: без него split считает любую серию пробелов одним разделителем и никогда не возвращает пустых строк; с ' ' разделитель – каждый пробел, поэтому двойные пробелы оставляют ''. maxsplit останавливается после стольких разрезов.",
)

VARIANTS = [
    dict(LINE="  a b,c  d"),
    dict(LINE="x,y,z"),
    dict(LINE="rope  lamp,map"),
]

SNIPPET = '''
line = "@LINE@"
print(line.split())
print(line.split(" "))
print(line.split(",", 1))
'''
