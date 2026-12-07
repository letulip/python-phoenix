FAMILY = dict(
    id="gym.counter-defaultdict", order=16, tier=1,
    title_en="Counter and defaultdict", title_ru="Counter и defaultdict",
    rule_en="Counter(items) counts in one call, most_common(n) gives the top, and a missing key reads as 0 without being "
            "added. defaultdict(list) or defaultdict(int) creates the missing value on first access, so grouping and "
            "counting need no if. Return dict(d) when callers should get a plain dict.",
    rule_ru="Counter(items) считает одним вызовом, most_common(n) даёт лидеров, а отсутствующий ключ читается как 0 и не "
            "добавляется. defaultdict(list) или defaultdict(int) создаёт отсутствующее значение при первом обращении, "
            "поэтому группировке и подсчёту не нужен if. Возвращай dict(d), если вызывающим нужен обычный словарь.",
    phrase_en="Counting is Counter, grouping is defaultdict(list): no key-exists dance.",
    concepts=["counter", "defaultdict", "dict-get", "setdefault"],
)
