FAMILY = dict(
    id="gym.str-cut", order=10, tier=1,
    title_en="Strings: cut and clean", title_ru="Строки: разрезать и почистить",
    rule_en="split() with no argument cuts on any run of whitespace and drops the empty pieces; split(',', 1) cuts once. "
            "strip() trims the edges only. casefold() is the honest case-insensitive comparison. replace() swaps every "
            "occurrence, or the first n. Strings never change in place: every method hands back a new string, so they chain.",
    rule_ru="split() без аргумента режет по любым сериям пробелов и выбрасывает пустые куски; split(',', 1) режет один раз. "
            "strip() обрезает только края. casefold() – честное сравнение без учёта регистра. replace() меняет все вхождения "
            "или первые n. Строки не меняются на месте: каждый метод возвращает новую строку, поэтому их можно сцеплять.",
    phrase_en="Strings are immutable, so I chain the cleanup: strip, lower, replace, split.",
    concepts=["split-join", "strip", "str-case", "replace", "str-methods"],
)
