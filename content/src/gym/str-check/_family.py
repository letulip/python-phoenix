FAMILY = dict(
    id="gym.str-check", order=11, tier=1,
    title_en="Strings: search and check", title_ru="Строки: искать и проверять",
    rule_en="text.startswith(p) instead of text[:len(p)] == p, and endswith((a, b, c)) takes a tuple. 'x in text' asks "
            "whether; text.find(x) asks where and gives -1 when it is not there. isdigit, isalpha and isalnum describe the "
            "whole string, and an empty string is False for all three.",
    rule_ru="text.startswith(p) вместо text[:len(p)] == p, а endswith((a, b, c)) принимает кортеж. 'x in text' спрашивает, "
            "есть ли; text.find(x) – где, и даёт -1, если нет. isdigit, isalpha и isalnum описывают всю строку целиком, а "
            "пустая строка даёт False для всех трёх.",
    phrase_en="I'll ask with in, find the position with find, and check prefixes with startswith.",
    concepts=["find-in", "str-methods", "str-case", "in-operator", "string-slicing"],
)
