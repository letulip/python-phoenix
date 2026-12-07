FAMILY = dict(
    id="gym.builtins", order=9, tier=1,
    title_en="range, len and isinstance", title_ru="range, len и isinstance",
    rule_en="range is half-open: start is in, stop is out, so 1..n is range(1, n + 1) and a countdown is range(n, 0, -1). "
            "A while loop with a counter is a range in disguise. len() sizes anything. isinstance(x, (int, float)) checks a "
            "type and its subclasses; bool is an int, so exclude it when it matters.",
    rule_ru="range полуоткрыт: start входит, stop нет, поэтому 1..n – это range(1, n + 1), а обратный отсчёт – range(n, 0, -1). "
            "Цикл while со счётчиком – это переодетый range. len() меряет что угодно. isinstance(x, (int, float)) проверяет тип "
            "и его наследников; bool – это int, исключай его, когда это важно.",
    phrase_en="I'll let range do the counting and check types with isinstance.",
    concepts=["range", "len", "isinstance", "while-loop", "sum"],
)
