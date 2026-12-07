META = dict(
    id="gym.builtins.range-reads", type="predict", order=10,
    difficulty=1, minutes=1, world="neutral",
    concepts=["range", "len"],
    core=["range", "len"],
    title="Read four ranges",
    statement_en="Write what this code prints, one line per print. A list prints with square brackets; an empty one is [].",
    hints_en=["range(stop) starts at 0; stop is never included; a negative step counts down and still stops before stop; len works on a range too."],
    hints_ru=["range(stop) начинается с 0; stop никогда не включается; отрицательный шаг считает вниз и всё равно останавливается перед stop; len работает и на range."],
    explanation_en="range is half-open like a slice: start is in, stop is out. That is why range(1, n + 1) is the idiom for 1..n, and why range(10, 0, -1) ends at 1, not 0.",
    explanation_ru="range полуоткрыт, как срез: start входит, stop нет. Поэтому range(1, n + 1) – идиома для 1..n, а range(10, 0, -1) заканчивается на 1, а не на 0.",
)

VARIANTS = [
    dict(A="4", B="2", C="7", S="2"),
    dict(A="3", B="1", C="6", S="1"),
    dict(A="0", B="5", C="11", S="3"),
]

SNIPPET = '''
print(list(range(@A@)))
print(list(range(@B@, @C@)))
print(list(range(@C@, @B@, -@S@)))
print(len(range(@B@, @C@)))
'''
