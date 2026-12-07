FAMILY = dict(
    id="gym.lists", order=14, tier=1,
    title_en="Lists: append, pop, extend, in", title_ru="Списки: append, pop, extend, in",
    rule_en="append adds one item, extend adds every item of another iterable; both change the list in place and return "
            "None, while a + b builds a new list. pop() takes the last item out and gives it back, pop(0) the first. "
            "'x in items' replaces a search loop with a found flag.",
    rule_ru="append добавляет один элемент, extend – все элементы другого итерируемого; оба меняют список на месте и "
            "возвращают None, а a + b строит новый список. pop() вынимает последний элемент и отдаёт его, pop(0) – первый. "
            "x in items заменяет цикл поиска с флагом found.",
    phrase_en="append and pop at the end are O(1), so a list makes a good stack.",
    concepts=["list-methods", "in-operator", "list-index"],
)
