META = dict(
    id="gym.str-check.startswith-reads", type="predict", order=30,
    difficulty=1, minutes=1, world="neutral",
    concepts=["str-methods"],
    core=["startswith"],
    title="Read four prefix checks",
    statement_en="Write what this code prints, one line per print. Comparisons are case-sensitive.",
    hints_en=["A tuple means 'any of these'. The second argument of startswith is the position to check from."],
    hints_ru=["Кортеж значит «любой из этих». Второй аргумент startswith – позиция, с которой проверять."],
    explanation_en="startswith and endswith compare exactly, capitals included, take a tuple of options, and startswith(p, i) checks the prefix as if the string started at index i.",
    explanation_ru="startswith и endswith сравнивают точно, с учётом заглавных, принимают кортеж вариантов, а startswith(p, i) проверяет префикс так, будто строка начинается с индекса i.",
)

VARIANTS = [
    dict(NAME="report_2026.csv", P="rep", S=".txt", T=".csv", POS="1"),
    dict(NAME="IMG_0042.JPG", P="IMG", S=".jpg", T=".JPG", POS="0"),
    dict(NAME="README.md", P="read", S=".md", T=".txt", POS="4"),
]

SNIPPET = '''
name = "@NAME@"
print(name.startswith("@P@"), name.endswith("@S@"))
print(name.endswith(("@S@", "@T@")))
print(name.startswith("@P@", @POS@))
'''
