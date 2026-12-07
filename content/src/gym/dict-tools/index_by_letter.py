META = dict(
    id="gym.dict-tools.index-by-letter", type="cloze", order=60,
    difficulty=1, minutes=1, world="everyday",
    concepts=["setdefault", "dict-basics"],
    core=["setdefault", "append"],
    title="An index by first letter",
    statement_en="Fill in the dict method so index maps each first letter to the list of words that start with it, in order.",
    hints_en=["The method returns the list stored for the key, creating an empty one the first time."],
    hints_ru=["Метод возвращает список, сохранённый по ключу, и создаёт пустой при первом обращении."],
    explanation_en="index.setdefault(letter, []).append(word) is 'create if missing, then add' in one line: setdefault hands back the stored list, so append changes the list that lives in the dict.",
    explanation_ru="index.setdefault(letter, []).append(word) – это «создай, если нет, потом добавь» в одну строку: setdefault отдаёт сохранённый список, поэтому append меняет тот список, что живёт в словаре.",
)

VARIANTS = [
    dict(WORDS="'apple', 'avocado', 'banana'", INDEX="{'a': ['apple', 'avocado'], 'b': ['banana']}"),
    dict(WORDS="'serve', 'smash', 'lob'", INDEX="{'s': ['serve', 'smash'], 'l': ['lob']}"),
    dict(WORDS="'pixel'", INDEX="{'p': ['pixel']}"),
]

STARTER = '''
words = [@WORDS@]
index = {}
for word in words:
    index.___(word[0], []).append(word)
'''

SOLUTION = '''
words = [@WORDS@]
index = {}
for word in words:
    index.setdefault(word[0], []).append(word)
'''

TESTS = '''
def test_index(ns, check):
    check(ns["index"], @INDEX@, "index")
'''
