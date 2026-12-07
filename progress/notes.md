# Заметки владельца по плейтестам

Сюда складываем замечания после сессий (дата, упражнение, что не так), а рядом – еженедельные выгрузки
`python-phoenix-progress-YYYY-MM-DD.json` из экрана «Прогресс».

## Волна 1

- (пусто – ждём первых трёх сессий)

## 2026-11-05 · round 1

1. Hidden test shows identical-looking `expected` and `got` (`'tea x 2 3.00'` both) – the one-space difference was invisible because inline `code` collapsed whitespace. Fixed in feat/wave-1: whitespace preserved, the differing characters are highlighted, spaces inside the highlight are drawn as dots, multi-line output is compared line by line and lists element by element; the note under the block gives lengths, index and type.

2. No way to look at the module card from inside an exercise: the card is a one-time session step, and the «card» link on the map would leave the task (which records the attempt as `left`). Fixed in feat/wave-1: a «Карточка» button in the task header opens the current module's card in an overlay over the exercise (✕, Esc or a click outside closes it); the editor, timer and results stay as they were. Hidden in the placement test, like hints. Every opening is logged (event `cardPeek`, counter `cardPeeks` on the attempt).
3. The owner was told at an interview that he codes at middle level and asked, per task, how a middle and how a senior would solve it, with reasoning, plus 3–4 tasks per module. Done in feat/wave-1: every task and refactor (30 now) carries LEVELS, a middle and a senior solution with a note in both languages, both gated against the hidden tests and the examples; the outcome block shows them after the explanation (the plain solution is hidden when it equals one of the levels). Every module now has 4 tasks + 1 refactor: 15 new exercises, L0 is 259 minutes. Drills carry no levels. The old solution_alt of four exercises was folded into the levels.

## 2026-11-07 · wave 2: idiom gym (feat/wave-2)

After reviewing the owner's party-invite solution (index arithmetic, += in a loop, nested ifs) he asked for a trainer on the
idioms interviewers notice first, with repeated hands-on practice instead of reading. Built in feat/wave-2: the «Идиомы»
section with 8 families (41 drills, 123 data variants), two new drill types (rewrite, predict), a round of
five with spaced repetition (Leitner boxes 1/2/4/7/14/30 days, a miss returns tomorrow), the idiom rule after every drill,
a home-screen card, a per-family table on the progress screen, srs and rounds in the export. Tier 2 (sorting keys, itertools,
EAFP, f-string specs, string methods) is the next step once the owner has trained on tier 1.

### Wave 2 · round 1

1. The single-slice drills (last item, everything but the last, backwards copy) accepted `[i for i in items[:-1]]`: a comprehension is not a `for` statement, so "no loop" passed. Fixed in feat/wave-2: those three drills also forbid comprehensions and generator expressions and cap the body at one return line. The other rewrite drills were checked for the same trick: where a comprehension is the idiom it is allowed, elsewhere the structural tests already catch map/filter, elif chains and tuple-index tricks.

### Wave 2 · round 2 (2026-12-02)

1. PR #1 was merged at c858de9, so the round-1 slice fix (c386328) never reached main. It ships with this round's PR.
2. price-list rejected a correct solution (`enumerate(zip(...), start=1)`): the "no hand-held counter" check searched the
   source text for "+ 1" and found it in commented-out old code and in a docstring. All structural checks now read the
   syntax tree: `count_counters` finds `+=` and `x + 1` only in code; `body_lines` skips docstrings as well as comments,
   which also unbreaks "Swap without a temp" and the three single-slice drills when a docstring is present.
3. The owner copies the statement into docstrings and asked for that not to count as a paste. A paste that lands inside a
   docstring and leaves it closed where it was is now let in everywhere (drills and placement included) and never recorded.
   Comments still count: uncommenting pasted code would bypass the typing the guard is for.
4. Version 0.2.0 (sw.js, app.js, package.json): wave 2 shipped to main under 0.1.0.
5. A literal "null" showed after printed output (since wave 1) and at the top of every course-task outcome (since
   wave 2): a DOM append received null where it expected an element. Both spots fixed.

## 2026-12-07 · wave 3: the core (feat/wave-3)

1. The owner found the caesar senior solution unreadable (`str.maketrans(lower + upper, lower[k:] + lower[:k] + ...)`).
   A density count over all 30 senior solutions put it first (9 operations in one line), then censor (7) and slugify (6).
   All three were rewritten one idea per line: a named `rotate`, a named `mask`, named steps in slugify; the notes keep
   their wording and say why. Rule in CLAUDE.md.
2. The owner asked to drill the ~30 core tools until they are automatic. The core is now a catalog of 33 tools
   (`content/src/gym/_core.py`); every drill names what it trains, and the gate keeps each tool at three drills or more.
   Nine new families (built-ins, two string families, f-strings, sorting, lists, sets, Counter/defaultdict, deque/heapq)
   and one setdefault drill: 100 drills, 300 data variants. The gym screen shows a chip per tool (grey, orange, green at
   three mastered drills) and a chip opens a round of that tool only; the home card shows how many tools are automatic.
3. Version 0.3.0.

