FAMILY = dict(
    id="gym.fstrings", order=12, tier=1,
    title_en="f-string format specs", title_ru="f-строки: ширина и точность",
    rule_en="After the colon comes the spec: {name:<10} pads to 10 on the right, {price:>8.2f} pads to 8 on the left with two "
            "decimals, {n:03d} adds leading zeros, {x:+.1f} always shows the sign, {x:,.2f} adds thousands separators. {x!r} "
            "shows the repr, {x=} shows the name too.",
    rule_ru="После двоеточия идёт спецификатор: {name:<10} дополняет до 10 справа, {price:>8.2f} – до 8 слева с двумя знаками, "
            "{n:03d} добавляет ведущие нули, {x:+.1f} всегда показывает знак, {x:,.2f} ставит разделители тысяч. {x!r} "
            "показывает repr, {x=} – ещё и имя.",
    phrase_en="The format spec does the padding and rounding, so I never pad by hand.",
    concepts=["f-string", "format-spec"],
)
