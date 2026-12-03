/**
 * Where the docstrings are, read from plain text. In CoderPad mode the editor has no syntax tree, so this is a
 * small scanner of its own: comments, string literals with prefixes, escapes and triple quotes.
 * A paste that lands inside a docstring and leaves it closed where it was is prose, not code: the editor's paste
 * guard lets it in without blocking or recording it. Pure functions, tested with node --test.
 */

const PREFIX_CHAR = /[rRuUbBfFtT]/;
const IDENT_CHAR = /[A-Za-z0-9_]/;
const HEADER = /^(async\s+def|def|class)\b/;

/** Every string literal and comment: literals as {start, bodyStart, bodyEnd, end, quote, prefix, closed}. */
export function scan(text) {
  const literals = [];
  const comments = [];
  const n = text.length;
  let i = 0;
  while (i < n) {
    const ch = text[i];
    if (ch === "#") {
      const nl = text.indexOf("\n", i);
      const end = nl === -1 ? n : nl;
      comments.push({ start: i, end });
      i = end;
      continue;
    }
    if (ch !== '"' && ch !== "'") { i += 1; continue; }
    let start = i;
    while (start > 0 && i - start < 2 && PREFIX_CHAR.test(text[start - 1])) start -= 1;
    if (start > 0 && start < i && IDENT_CHAR.test(text[start - 1])) start = i; // part of a name, not a prefix
    const triple = text.startsWith(ch.repeat(3), i);
    const quote = triple ? ch.repeat(3) : ch;
    const bodyStart = i + quote.length;
    let j = bodyStart;
    let closed = false;
    while (j < n) {
      if (text[j] === "\\") { j += 2; continue; }
      if (!triple && text[j] === "\n") break;
      if (text.startsWith(quote, j)) { closed = true; break; }
      j += 1;
    }
    const bodyEnd = Math.min(j, n);
    const end = closed ? bodyEnd + quote.length : bodyEnd;
    literals.push({ start, bodyStart, bodyEnd, end, quote, prefix: text.slice(start, i).toLowerCase(), closed });
    i = end;
  }
  return { literals, comments };
}

/** The text with comments blanked and literal contents replaced, so brackets and colons inside them do not count. */
function mask(text, { literals, comments }) {
  const chars = text.split("");
  for (const c of comments) for (let k = c.start; k < c.end; k++) chars[k] = " ";
  for (const l of literals) for (let k = l.start; k < l.end; k++) if (chars[k] !== "\n") chars[k] = "s";
  return chars.join("");
}

/** Is this literal the first statement of the module, a function or a class? */
function isDocstring(text, masked, literal) {
  if (/[fbt]/.test(literal.prefix)) return false; // f-, byte and template strings are not docstrings
  const rest = masked.slice(literal.end, (masked.indexOf("\n", literal.end) + 1 || masked.length + 1) - 1);
  if (literal.closed && rest.trim() && !rest.trim().startsWith(";")) return false; // part of a longer expression
  let k = literal.start - 1;
  while (k >= 0 && /\s/.test(masked[k])) k -= 1;
  if (k < 0) return true; // module docstring
  if (masked[k] !== ":") return false;
  let depth = 0;
  let lineStart = 0;
  for (let p = k - 1; p >= 0; p--) {
    const c = masked[p];
    if (c === ")" || c === "]" || c === "}") depth += 1;
    else if (c === "(" || c === "[" || c === "{") { depth -= 1; if (depth < 0) return false; } // a colon inside brackets
    else if (c === "\n" && depth === 0) {
      let q = p - 1;
      while (q >= 0 && (masked[q] === " " || masked[q] === "\t")) q -= 1;
      if (q >= 0 && masked[q] === "\\") continue; // backslash continuation
      lineStart = p + 1;
      break;
    }
  }
  return HEADER.test(masked.slice(lineStart, k + 1).trim());
}

/** The docstring whose body holds `pos` (between the quotes), or null. */
export function docstringAt(text, pos) {
  const found = scan(text);
  const literal = found.literals.find((l) => l.bodyStart <= pos && pos <= l.bodyEnd);
  if (!literal) return null;
  return isDocstring(text, mask(text, found), literal) ? literal : null;
}

/**
 * True when replacing text[from, to) with `inserted` happens inside one docstring and leaves it closed exactly where
 * it was: pasted quotes or a trailing backslash that would end the docstring early make it false.
 */
export function pasteStaysInDocstring(text, from, to, inserted) {
  const before = docstringAt(text, from);
  if (!before || from < before.bodyStart || to > before.bodyEnd) return false;
  const next = text.slice(0, from) + inserted + text.slice(to);
  const after = docstringAt(next, from);
  const shift = inserted.length - (to - from);
  return !!after && after.start === before.start && after.closed === before.closed && after.bodyEnd === before.bodyEnd + shift;
}
