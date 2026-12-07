META = dict(
    id="gym.fstrings.spec-reads", type="predict", order=20,
    difficulty=2, minutes=2, world="bybit",
    concepts=["format-spec"],
    core=["fstring-spec"],
    title="Read four format specs",
    statement_en="Write what this code prints, one line per print. The square brackets show where the padding ends, so count the spaces.",
    hints_en=[">9.2f: two decimals, padded on the left to 9 characters; <9.1f: one decimal, padded on the right; +.1f always shows the sign; ,.2f adds a comma every three digits."],
    hints_ru=[">9.2f: два знака, дополнение слева до 9 символов; <9.1f: один знак, дополнение справа; +.1f всегда показывает знак; ,.2f ставит запятую через каждые три цифры."],
    explanation_en="Width counts every character, the minus sign and the dot included, and precision rounds before padding. An int is formatted with f just like a float, so 68000 becomes 68000.00.",
    explanation_ru="Ширина считает каждый символ, включая минус и точку, а точность округляет до дополнения. int форматируется через f так же, как float, поэтому 68000 становится 68000.00.",
)

VARIANTS = [
    dict(X="1234.567"),
    dict(X="-3.14159"),
    dict(X="68000"),
]

SNIPPET = '''
price = @X@
print(f"[{price:>9.2f}]")
print(f"[{price:<9.1f}]")
print(f"{price:+.1f}|{price:,.2f}")
'''
