import { test } from "node:test";
import assert from "node:assert/strict";
import { docstringAt, pasteStaysInDocstring } from "../src/editor/docstring.js";

/** `|` marks the cursor; returns [text without the marker, cursor position]. */
function at(source) {
  const pos = source.indexOf("|");
  return [source.slice(0, pos) + source.slice(pos + 1), pos];
}
const pasteAt = (source, inserted) => { const [text, pos] = at(source); return pasteStaysInDocstring(text, pos, pos, inserted); };
const PASTE = "Rewrite it with zip and enumerate.\nNo range(len(...)) may remain.";

test("function, class and module docstrings accept a pasted paragraph", () => {
  assert.equal(pasteAt('def f(a):\n    """|"""\n    return a\n', PASTE), true);
  assert.equal(pasteAt('def f(a):\n    """Doc: |\n    """\n    return a\n', PASTE), true);
  assert.equal(pasteAt("class Shelf:\n    '''|'''\n", PASTE), true);
  assert.equal(pasteAt('"""|"""\nimport math\n', PASTE), true);
  assert.equal(pasteAt('async def f():\n    """|"""\n', PASTE), true);
  assert.equal(pasteAt('def f(): """|"""\n', PASTE), true);
  assert.equal(pasteAt('def f():\n    r"""|"""\n', PASTE), true);
});

test("headers over several lines, comments and annotations do not confuse the scanner", () => {
  assert.equal(pasteAt('def price_list(\n    names,\n    prices,\n) -> list[str]:  # numbered\n    # why: the owner asked\n    """|"""\n', PASTE), true);
  assert.equal(pasteAt('# a comment with """ in it\ndef f():\n    """|"""\n', PASTE), true);
  assert.equal(pasteAt('x = "it\'s"\ndef f():\n    """|"""\n', PASTE), true);
});

test("code, comments and ordinary strings are not docstrings", () => {
  assert.equal(pasteAt("def f(a):\n    |return a\n", PASTE), false);
  assert.equal(pasteAt("def f(a):\n    # |\n    return a\n", PASTE), false);
  assert.equal(pasteAt('def f():\n    x = 1\n    """|"""\n', PASTE), false);
  assert.equal(pasteAt('def f():\n    text = """|"""\n', PASTE), false);
  assert.equal(pasteAt('def f():\n    return """|"""\n', PASTE), false);
  assert.equal(pasteAt('if ready:\n    """|"""\n', PASTE), false);
  assert.equal(pasteAt('table = {"key": """|"""}\n', PASTE), false);
  assert.equal(pasteAt('def f():\n    f"""|"""\n', PASTE), false);
  assert.equal(pasteAt('def f():\n    """|""".strip()\n', PASTE), false);
});

test("a paste that would close the docstring early is refused", () => {
  assert.equal(pasteAt('def f():\n    """|"""\n', 'text"""\nimport os\n"""'), false);
  assert.equal(pasteAt('def f():\n    """|"""\n', "ends with a backslash \\"), false);
  assert.equal(pasteAt('def f():\n    "|"\n', "two\nlines"), false, "a newline ends a single-quoted docstring");
  assert.equal(pasteAt('def f():\n    "|"\n', "one line"), true);
  assert.equal(pasteAt('def f():\n    """|"""\n', 'a "quoted" word and \'another\''), true);
});

test("a selection that reaches outside the docstring is refused", () => {
  const text = 'def f(a):\n    """Old doc."""\n    return a\n';
  const docStart = text.indexOf("Old");
  assert.equal(pasteStaysInDocstring(text, docStart, docStart + 8, PASTE), true, "replace the docstring text");
  assert.equal(pasteStaysInDocstring(text, docStart, text.indexOf("return") + 6, PASTE), false, "replace into the code");
  assert.equal(pasteStaysInDocstring(text, 0, docStart, PASTE), false, "start in the header");
});

test("docstringAt reports the literal and stays null outside", () => {
  const [text, pos] = at('def f():\n    """Do|c."""\n');
  const literal = docstringAt(text, pos);
  assert.equal(literal.quote, '"""');
  assert.equal(text.slice(literal.bodyStart, literal.bodyEnd), "Doc.");
  assert.equal(docstringAt(text, 0), null);
});
