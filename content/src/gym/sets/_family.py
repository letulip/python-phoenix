FAMILY = dict(
    id="gym.sets", order=15, tier=1,
    title_en="Sets: unique, common, difference", title_ru="Множества: уникальное, общее, разница",
    rule_en="set(items) drops duplicates, so the number of distinct items is len(set(items)). a | b is everything, a & b "
            "what both have, a - b what only a has. 'in' on a set is O(1): build the set once, outside the loop. Sets "
            "have no order, so print sorted(s).",
    rule_ru="set(items) выбрасывает дубликаты, поэтому число разных элементов – len(set(items)). a | b – всё, a & b – общее, "
            "a - b – то, что есть только в a. in по множеству – O(1): строй множество один раз, вне цикла. У множеств нет "
            "порядка, поэтому печатай sorted(s).",
    phrase_en="I'll turn it into a set, so lookups are O(1) and duplicates are gone.",
    concepts=["set-basics", "set-ops", "in-operator", "len"],
)
