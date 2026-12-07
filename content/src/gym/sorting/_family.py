FAMILY = dict(
    id="gym.sorting", order=13, tier=1,
    title_en="sorted, min and max with key", title_ru="sorted, min и max с key",
    rule_en="sorted(items, key=len) returns a new list ordered by what key returns; reverse=True flips it; equal keys keep "
            "their order. list.sort() sorts in place and returns None. max(items, key=...) returns the element itself, "
            "and default= answers for an empty input instead of ValueError.",
    rule_ru="sorted(items, key=len) возвращает новый список, упорядоченный по тому, что вернул key; reverse=True переворачивает; "
            "равные ключи сохраняют порядок. list.sort() сортирует на месте и возвращает None. max(items, key=...) возвращает "
            "сам элемент, а default= отвечает за пустой вход вместо ValueError.",
    phrase_en="The key function says what to compare, so I never write the comparison loop myself.",
    concepts=["sorted-key", "min-max-key", "lambda", "reverse-sort", "len"],
)
