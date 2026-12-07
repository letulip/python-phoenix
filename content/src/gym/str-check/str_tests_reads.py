META = dict(
    id="gym.str-check.str-tests-reads", type="predict", order=80,
    difficulty=2, minutes=2, world="neutral",
    concepts=["str-methods"],
    core=["str-tests"],
    title="Read isdigit, isalpha, isalnum",
    statement_en="For each string the loop prints its repr and three booleans: isdigit, isalpha, isalnum. Write the four lines.",
    hints_en=["Each method describes the whole string: one character that does not fit makes it False, and an empty string is False for all three. Letters with accents are letters."],
    hints_ru=["Каждый метод описывает всю строку: один неподходящий символ даёт False, а пустая строка – False для всех трёх. Буквы с диакритикой – тоже буквы."],
    explanation_en="isdigit: only digits; isalpha: only letters, any alphabet; isalnum: letters or digits. Spaces, signs and dots break all three, which is why '-7' and '4.2' are not 'digit strings'.",
    explanation_ru="isdigit – только цифры; isalpha – только буквы любого алфавита; isalnum – буквы или цифры. Пробелы, знаки и точки ломают все три, поэтому '-7' и '4.2' – не «строки из цифр».",
)

VARIANTS = [
    dict(ITEMS="'42', 'abc', 'a1', '4.2'"),
    dict(ITEMS="'', ' ', 'Ünal', '-7'"),
    dict(ITEMS="'R2D2', 'pixel', '007', 'hi!'"),
]

SNIPPET = '''
for s in [@ITEMS@]:
    print(repr(s), s.isdigit(), s.isalpha(), s.isalnum())
'''
