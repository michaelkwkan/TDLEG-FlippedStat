#!/usr/bin/env python3
"""Focused Markdown -> HTML converter for the FlippedStat v12.x chapter files
(W7-W14, E1-E4). Written for Phase 5 of the 2026-12-17 consistency job.

No markdown library exists on this VM and no pandoc is installed, so this is a
small purpose-built converter for the constructs actually present in these 12
files (surveyed 2026-12-17, see BUILD_RECORD.md):

  headings (# .. ####, topic heading -> h2), paragraphs, **bold**, *italic*,
  `code`, [text](url) links, -/* numbered lists (nested), GFM tables,
  > blockquotes (incl. **Extension** runs -> <div class="callout extension">),
  ```r / ```text / ```python / bare fences, :::callout / :::ai / :::extension /
  :::workbench / :::equation fences, $$ display math, $...$ inline math,
  <details> answer blocks, --- rules, <!-- --> comment markers (dropped).

Math delimiters: the frozen site's MathJax config only enables \\(...\\) and
\\[...\\] (no $ delimiters), so $...$ is translated to \\(...\\) and $$...$$
to \\[...\\] at build time. TeX content is unchanged except a literal < inside
maths becomes \\lt (the same fix the W1-W6 fix pass applied to sources).
HK$ currency is never treated as a math delimiter (opener $ must not be
preceded by a letter/digit; closer $ must not be followed by one; purely
numeric content is left literal).

Output classes follow the W1-W6 compiled build exactly: <section class="lesson"
data-topic="...">, .callout.note / .callout.extension, .workbench, .fsaeq,
pre.r-code / pre.r-output / pre.python-code, .fs15-deck slides bar.

Fails loudly (ConvError) on any construct it does not recognise, any unclosed
fence/callout/details, any live placeholder, or any <script> in content.
"""
import html, re

class ConvError(Exception):
    pass

# ---------------------------------------------------------------- inline ---

_CODE_RE = re.compile(r'`([^`\n]+)`')
_MATH_DISPLAY_INLINE_RE = re.compile(r'\$\$([^\$\n]+)\$\$')
_BOLD_RE = re.compile(r'\*\*([^*]+)\*\*')
_ITALIC_RE = re.compile(r'\*([^*]+)\*')
_LINK_RE = re.compile(r'\[([^\]]+)\]\(([^)\s]+)\)')
_ATTR_RE = re.compile(r'(\w+)="((?:\\.|[^"\\])*)"')
_NUMERIC_RE = re.compile(r'^[\d][\d,]*(\.\d+)?$')

def _unescape_attr(v):
    return v.replace("\\'", "'").replace('\\"', '"').replace('\\\\', '\\')

def _math_fix(tex):
    r"""TeX for a \(...\) / \[...\] span: < becomes \lt (raw < would be eaten
    by the HTML parser, W1-W6 MathJax guard); & becomes &amp; (MathJax reads
    the decoded text, so it still sees &)."""
    return tex.replace('<', r'\lt').replace('&', '&amp;')

def _convert_dollar_math(text, stats, ctx):
    r"""Convert $...$ pairs on one line to \(...\). text has no code spans
    (extracted before this runs) and no $$ pairs (handled before this runs).
    Leaves HK$ and purely-numeric $...$ (currency) literal; records every
    conversion and every leftover $ for the build log."""
    out = []
    i = 0
    n = len(text)
    while True:
        j = text.find('$', i)
        if j < 0:
            out.append(text[i:])
            break
        # opener? not preceded by a letter/digit, not followed by space
        if (j > 0 and (text[j-1].isalnum())) or (j+1 < n and text[j+1] in ' \t'):
            out.append(text[i:j+1])
            i = j+1
            continue
        k = text.find('$', j+1)
        if k < 0:
            out.append(text[i:])
            # no closer: a $ followed by a digit is a currency amount
            # ($42.87), not unclosed maths — do not log it as unclosed
            if not (j+1 < n and text[j+1].isdigit()):
                stats.setdefault('unclosed_dollar_lines', []).append((ctx, text.strip()[:100]))
            break
        content = text[j+1:k]
        # closer must not be followed by a letter/digit, content non-empty, no $ inside
        if (k+1 < n and text[k+1].isalnum()) or not content.strip() or content.strip() == '':
            out.append(text[i:j+1])
            i = j+1
            continue
        if _NUMERIC_RE.match(content.strip()):
            stats.setdefault('currency_left', []).append((ctx, content.strip()))
            out.append(text[i:k+1])
            i = k+1
            continue
        if 'HK' in content:
            stats.setdefault('hk_in_math', []).append((ctx, content[:80]))
            out.append(text[i:k+1])
            i = k+1
            continue
        stats.setdefault('dollar_math', []).append((ctx, content[:80]))
        out.append(text[i:j])
        out.append('\\(' + _math_fix(content) + '\\)')
        i = k+1
    return ''.join(out)

def inline(text, stats, ctx):
    """Convert one inline text run (paragraph, heading, list item, table cell,
    details text) to HTML. Returns the HTML fragment."""
    if '⟦' in text or '⟧' in text:
        raise ConvError(f'{ctx}: live placeholder marker in text: {text[:100]!r}')
    # 1. extract code spans
    codes = []
    def _code(m):
        codes.append(m.group(1))
        return '\x00C%d\x00' % (len(codes)-1)
    text = _CODE_RE.sub(_code, text)
    # 2. inline $$...$$ -> \[...\]
    def _dd(m):
        stats.setdefault('display_math_inline', []).append((ctx, m.group(1)[:60]))
        return '\\[' + _math_fix(m.group(1)) + '\\]'
    text = _MATH_DISPLAY_INLINE_RE.sub(_dd, text)
    # 3. $...$ -> \(...\)
    text = _convert_dollar_math(text, stats, ctx)
    # 4. escape HTML (placeholders survive: they contain no HTML chars)
    text = html.escape(text)
    # 5. links, bold, italic on the escaped text
    text = _LINK_RE.sub(lambda m: '<a href="%s">%s</a>' % (html.escape(m.group(2), quote=True), m.group(1)), text)
    text = _BOLD_RE.sub(r'<strong>\1</strong>', text)
    text = _ITALIC_RE.sub(r'<em>\1</em>', text)
    # 6. restore code spans (escaped) and check for leftover $ / _ emphasis
    def _restore(m):
        return '<code>' + html.escape(codes[int(m.group(1))]) + '</code>'
    text = re.sub(r'\x00C(\d+)\x00', _restore, text)
    if '$' in text:
        stats.setdefault('leftover_dollar', []).append((ctx, re.sub(r'<[^>]+>', '', text)[:100]))
    return text

# ---------------------------------------------------------------- blocks ---

_HEADING_RE = re.compile(r'^(#{1,6})\s+(.*)$')
_FENCE_RE = re.compile(r'^```(\w*)\s*$')
_CALLOUT_RE = re.compile(r'^:::(callout|ai|extension|workbench|equation)(\{(.*)\})?\s*$')
_TABLE_SEP_RE = re.compile(r'^\s*\|(?:\s*:?-{3,}:?\s*\|)+\s*$')
_LIST_RE = re.compile(r'^(\s*)([-*+]|\d+[.)])\s+(.*)$')
_HR_RE = re.compile(r'^---+\s*$')

_FENCE_CLASS = {'r': 'r-code', 'text': 'r-output', 'python': 'python-code', '': 'r-output'}

def _parse_attrs(s, ctx):
    attrs = {}
    if not s:
        return attrs
    for m in _ATTR_RE.finditer(s):
        attrs[m.group(1)] = _unescape_attr(m.group(2))
    if not attrs and s.strip():
        raise ConvError(f'{ctx}: unparsable ::: attributes: {s!r}')
    return attrs

def heading_level(md_level, topic_level, is_topic_heading):
    """Topic heading -> h2. Headings at/below the topic level that are not the
    topic heading itself (R-block headings like '# 13.1-a') -> h3. Deeper
    headings demote in step. Caps at h6."""
    if is_topic_heading:
        return 2
    if md_level <= topic_level:
        return 3
    return min(2 + (md_level - topic_level), 6)

def _preprocess_table_lines(lines):
    """Split two table shapes the block parser cannot take as written.

    Rule A -- a table header carried inline at the end of another line
    (observed in E3.10: ``1. Logistic decile table: | bin | n | ... |``
    followed by the separator row). Split it into the lead-in line and a
    standalone header row, so the list item renders and the table follows
    as a sibling block.
    Rule B -- prose trailing after the final ``|`` of a table row (also
    E3.10: the last decile row ends ``... | 0.642 |. Its points ...``).
    Split the prose off into its own paragraph line.
    Both rules are safe by construction: they fire only when the next
    non-blank line is a table separator (A) or the line is a table row
    with non-empty text after its last pipe (B)."""
    out = []
    i = 0
    while i < len(lines):
        l = lines[i]
        if '|' in l and not l.lstrip().startswith('|'):
            j = i + 1
            while j < len(lines) and lines[j].strip() == '':
                j += 1
            if j < len(lines) and _TABLE_SEP_RE.match(lines[j]):
                p = l.index('|')
                head, header = l[:p].rstrip(), l[p:].rstrip()
                if head:
                    out.append(head)
                out.append(header)
                i += 1
                continue
        if l.lstrip().startswith('|') and not _TABLE_SEP_RE.match(l):
            k = l.rfind('|')
            tail = l[k + 1:].strip()
            if tail:
                out.append(l[:k + 1])
                out.append(tail)
                i += 1
                continue
        out.append(l)
        i += 1
    return out

def convert_blocks(lines, stats, ctx, topic_level):
    """Convert a list of source lines (one topic body, or the inner lines of a
    blockquote / ::: fence) to HTML. Returns the HTML string."""
    lines = _preprocess_table_lines(lines)
    out = []
    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        # HTML comment line: counting marker, dropped
        if line.strip().startswith('<!--') and line.strip().endswith('-->'):
            stats['comments_dropped'] = stats.get('comments_dropped', 0) + 1
            i += 1
            continue
        # heading
        m = _HEADING_RE.match(line)
        if m:
            hl = heading_level(len(m.group(1)), topic_level, False)
            out.append('<h%d>%s</h%d>' % (hl, inline(m.group(2).strip(), stats, ctx), hl))
            stats['headings'] = stats.get('headings', 0) + 1
            i += 1
            continue
        # fenced code
        m = _FENCE_RE.match(line)
        if m:
            lang = m.group(1)
            if lang not in _FENCE_CLASS:
                raise ConvError(f'{ctx}: unknown fence language {lang!r} at line: {line[:60]!r}')
            j = i + 1
            body = []
            while j < n and not _FENCE_RE.match(lines[j]):
                body.append(lines[j])
                j += 1
            if j >= n:
                raise ConvError(f'{ctx}: unclosed ```{lang} fence starting at: {line[:60]!r}')
            code = '\n'.join(body)
            if '<script' in code.lower():
                raise ConvError(f'{ctx}: <script> inside code fence')
            cls = _FENCE_CLASS[lang]
            out.append('<pre class="%s">%s</pre>' % (cls, html.escape(code)))
            stats['fences'] = stats.get('fences', 0) + 1
            stats['fence_' + cls] = stats.get('fence_' + cls, 0) + 1
            i = j + 1
            continue
        # ::: fence
        m = _CALLOUT_RE.match(line)
        if m:
            kind = m.group(1)
            attrs = _parse_attrs(m.group(3), ctx)
            j = i + 1
            body = []
            while j < n and lines[j].strip() != ':::':
                body.append(lines[j])
                j += 1
            if j >= n:
                raise ConvError(f'{ctx}: unclosed :::{kind} fence')
            stats['fence_' + kind] = stats.get('fence_' + kind, 0) + 1
            if kind == 'equation':
                out.append(convert_blocks(body, stats, ctx, topic_level))
            else:
                title = attrs.get('title', '')
                if kind == 'callout':
                    head = '<strong>%s</strong>' % html.escape(title) if title else ''
                    out.append('<div class="callout note">\n%s\n%s\n</div>' % (
                        head, convert_blocks(body, stats, ctx, topic_level)))
                elif kind == 'ai':
                    head = '<strong>%s</strong>' % html.escape(title) if title else ''
                    out.append('<div class="callout note">\n%s\n%s\n</div>' % (
                        head, convert_blocks(body, stats, ctx, topic_level)))
                elif kind == 'extension':
                    pre = attrs.get('prerequisite', '')
                    t = '<strong>%s.</strong>' % html.escape(title) if title else ''
                    p = ' Prerequisite: %s.' % html.escape(pre) if pre else ''
                    out.append('<div class="callout extension">\n<p>%s%s</p>\n%s\n</div>' % (
                        t, p, convert_blocks(body, stats, ctx, topic_level)))
                elif kind == 'workbench':
                    head = '<strong>%s</strong>' % html.escape(title) if title else ''
                    out.append('<div class="workbench">\n%s\n%s\n</div>' % (
                        head, convert_blocks(body, stats, ctx, topic_level)))
            i = j + 1
            continue
        if line.strip() == ':::':
            raise ConvError(f'{ctx}: stray ::: closer at: {line[:60]!r}')
        # $$ display block
        if line.strip() == '$$':
            j = i + 1
            body = []
            while j < n and lines[j].strip() != '$$':
                body.append(lines[j])
                j += 1
            if j >= n:
                raise ConvError(f'{ctx}: unclosed $$ display block')
            stats['display_math_block'] = stats.get('display_math_block', 0) + 1
            out.append('<div class="fsaeq">\n\\[\n%s\n\\]\n  </div>' % _math_fix('\n'.join(body)))
            i = j + 1
            continue
        # table
        if line.lstrip().startswith('|'):
            j = i
            rows = []
            while j < n and lines[j].lstrip().startswith('|'):
                rows.append(lines[j])
                j += 1
            if len(rows) < 2 or not _TABLE_SEP_RE.match(rows[1]):
                raise ConvError(f'{ctx}: table without separator row at: {line[:80]!r}')
            def cells(r):
                return [c.strip() for c in r.strip().strip('|').split('|')]
            seps = cells(rows[1])
            aligns = []
            for s in seps:
                s = s.strip()
                if s.startswith(':') and s.endswith(':'): aligns.append(' style="text-align:center"')
                elif s.endswith(':'): aligns.append(' style="text-align:right"')
                elif s.startswith(':'): aligns.append(' style="text-align:left"')
                else: aligns.append('')
            parts = ['<table>']
            hdr = cells(rows[0])
            parts.append('<tr>' + ''.join('<th%s>%s</th>' % (aligns[k] if k < len(aligns) else '', inline(c, stats, ctx)) for k, c in enumerate(hdr)) + '</tr>')
            for r in rows[2:]:
                cs = cells(r)
                parts.append('<tr>' + ''.join('<td%s>%s</td>' % (aligns[k] if k < len(aligns) else '', inline(c, stats, ctx)) for k, c in enumerate(cs)) + '</tr>')
            parts.append('</table>')
            out.append('\n'.join(parts))
            stats['tables'] = stats.get('tables', 0) + 1
            i = j
            continue
        # list
        if _LIST_RE.match(line):
            block, i = _collect_list(lines, i, stats, ctx, topic_level)
            out.append(block)
            continue
        # <details> block
        if line.lstrip().startswith('<details'):
            block, i = _collect_details(lines, i, stats, ctx, topic_level)
            out.append(block)
            continue
        if line.lstrip().startswith('</details'):
            raise ConvError(f'{ctx}: stray </details> at: {line[:60]!r}')
        # horizontal rule
        if _HR_RE.match(line.strip()):
            out.append('<hr>')
            i += 1
            continue
        # raw HTML line: only <details>/<summary> are allowed; anything else fails
        if line.lstrip().startswith('<'):
            raise ConvError(f'{ctx}: unrecognised raw HTML line: {line[:80]!r}')
        # blockquote: run of '>' lines; Extension-headed runs become callout
        # boxes like the :::extension fences (BRIEF §10). Inner lines are
        # converted recursively, so fences, $$ blocks, lists and nested
        # quotes inside a quote all work. A truly blank line ends the run;
        # a bare '>' line is a blank line inside the quote.
        if line.lstrip().startswith('>'):
            j = i
            inner = []
            while j < n:
                s = lines[j].lstrip()
                if not s.startswith('>'):
                    break
                rest = s[1:]
                inner.append(rest[1:] if rest[:1] == ' ' else rest)
                j += 1
            while inner and not inner[-1].strip():
                inner.pop()
            first = next((x.strip() for x in inner if x.strip()), '')
            is_ext = bool(re.match(r'^\*\*Extension\b', first)
                          or re.match(r'^#{1,4}\s.*\(\*?Extension\*?\)', first))
            stats['blockquotes'] = stats.get('blockquotes', 0) + 1
            body = convert_blocks(inner, stats, ctx, topic_level)
            if is_ext:
                stats['blockquote_extension'] = stats.get('blockquote_extension', 0) + 1
                out.append('<div class="callout extension">\n%s\n</div>' % body)
            else:
                out.append('<blockquote>\n%s\n</blockquote>' % body)
            i = j
            continue
        # paragraph: consecutive lines until a blank line or a block start
        j = i
        para = []
        while j < n:
            l = lines[j]
            if not l.strip():
                break
            if (_HEADING_RE.match(l) or _FENCE_RE.match(l) or _CALLOUT_RE.match(l)
                    or l.strip() == '$$' or l.lstrip().startswith('|')
                    or _LIST_RE.match(l) or l.lstrip().startswith('<details')
                    or l.lstrip().startswith('>')
                    or _HR_RE.match(l.strip()) or l.strip() == ':::'):
                break
            # strip inline HTML comments inside paragraph lines
            if '<!--' in l:
                stats['comments_dropped'] = stats.get('comments_dropped', 0) + 1
                l = re.sub(r'<!--.*?-->', ' ', l)
            para.append(l.strip())
            j += 1
        if not para:
            raise ConvError(f'{ctx}: empty paragraph at line {i}: {line[:80]!r}')
        out.append('<p>%s</p>' % inline(' '.join(para), stats, ctx))
        i = j
    return '\n'.join(out)

def _collect_list(lines, i, stats, ctx, topic_level):
    """Collect a list block starting at lines[i]; returns (html, next_index).
    Nested by indentation (2 spaces per level in these files). A fenced code
    block inside a list item is emitted as a sibling <pre> after the list
    (content preserved, order preserved)."""
    n = len(lines)
    items = []  # (indent, ordered, marker, text_lines)
    j = i
    while j < n:
        l = lines[j]
        if not l.strip():
            # blank line: peek ahead; list continues only if a list line follows
            k = j + 1
            while k < n and not lines[k].strip():
                k += 1
            if k < n and _LIST_RE.match(lines[k]):
                j = k
                continue
            break
        m = _LIST_RE.match(l)
        if m:
            indent = len(m.group(1).replace('\t', '    '))
            ordered = m.group(2)[0].isdigit()
            items.append([indent, ordered, m.group(3).strip()])
            j += 1
            continue
        if _FENCE_RE.match(l) or _CALLOUT_RE.match(l) or _HEADING_RE.match(l) \
                or l.strip() == '$$' or l.lstrip().startswith('|') \
                or l.lstrip().startswith('<details') or _HR_RE.match(l.strip()):
            break
        # continuation line: must be indented past the last item's marker
        if items and (len(l) - len(l.lstrip())) >= 2:
            items[-1][2] += ' ' + l.strip()
            j += 1
            continue
        break
    if not items:
        raise ConvError(f'{ctx}: list collector found no items at line {i}')
    stats['list_items'] = stats.get('list_items', 0) + len(items)
    stats['lists'] = stats.get('lists', 0) + 1
    # build nesting tree by indent
    def render(sub, start, depth):
        # sub: list of item dicts at this level; returns (html, next index in sub)
        tag = 'ol' if sub[0][1] else 'ul'
        parts = ['<%s>' % tag]
        k = 0
        while k < len(sub):
            it = sub[k]
            # children: following items with greater indent
            kids = []
            k += 1
            while k < len(sub) and sub[k][0] > it[0]:
                kids.append(sub[k])
                k += 1
            inner = inline(it[2], stats, ctx)
            if kids:
                inner += '\n' + render(kids, 0, depth+1)
            parts.append('<li>%s</li>' % inner)
        parts.append('</%s>' % tag)
        return '\n'.join(parts)
    return render(items, 0, 0), j

def _collect_details(lines, i, stats, ctx, topic_level):
    """<details><summary>..</summary>...</details>, single-line or multi-line.
    Inner content is converted as blocks (multi-line) or inline (single-line)."""
    n = len(lines)
    first = lines[i]
    m = re.match(r'\s*<details><summary>(.*?)</summary>(.*)', first)
    if not m:
        raise ConvError(f'{ctx}: malformed <details> open at: {first[:80]!r}')
    summary, rest = m.group(1), m.group(2)
    if '</details>' in rest:
        content = rest.split('</details>')[0]
        stats['details'] = stats.get('details', 0) + 1
        return ('<details><summary>%s</summary>%s</details>' % (
            inline(summary, stats, ctx), inline(content, stats, ctx)), i + 1)
    # multi-line: collect until </details>
    j = i + 1
    body = []
    while j < n and '</details>' not in lines[j]:
        body.append(lines[j])
        j += 1
    if j >= n:
        raise ConvError(f'{ctx}: unclosed <details> starting at: {first[:60]!r}')
    stats['details'] = stats.get('details', 0) + 1
    inner = convert_blocks(body, stats, ctx, topic_level)
    return ('<details><summary>%s</summary>\n%s\n</details>' % (
        inline(summary, stats, ctx), inner), j + 1)

# ------------------------------------------------------------ topic split ---

TOPIC_PATTERNS = [
    (re.compile(r'^# Topic (\d+\.\d+)\s+(.*)$'), 'W7/W8'),
    (re.compile(r'^## (\d+\.\d+)\s+(.*)$'), 'W9-W14'),
    (re.compile(r'^## (E[14]\.\d+)\s+(.*)$'), 'E1/E4'),
    (re.compile(r'^# (E[23]\.\d+)\s+(.*)$'), 'E2/E3'),
]

def split_topics(lines, fname):
    """Split a chapter file's lines into (topic_id, title, body_lines, topic_md_level).
    Only Part A lesson text is returned: for W9+/E files, from the first topic
    heading to the Part B heading; for W7/W8, to the Change Notes heading.
    Fence-aware: headings inside ``` fences are not topic headings."""
    topics = []
    in_fence = False
    cur = None
    end_re = re.compile(r'^#{1,2} Part B\b')
    end_re_w78 = re.compile(r'^# Week \d+ Draft — Change Notes')
    started = False
    for idx, line in enumerate(lines):
        if re.match(r'^(> )?```', line):
            in_fence = not in_fence
        if in_fence:
            if cur is not None:
                cur[2].append(line)
            continue
        if cur is not None and (end_re.match(line) or end_re_w78.match(line)):
            topics.append(tuple(cur))
            cur = None
            break
        hit = None
        for pat, _ in TOPIC_PATTERNS:
            m = pat.match(line)
            if m:
                hit = (m.group(1), m.group(2).strip())
                break
        if hit:
            md_level = len(line.split(' ')[0])
            if cur is not None:
                topics.append(tuple(cur))
            cur = [hit[0], hit[1], [], md_level]
            started = True
            continue
        if cur is not None:
            cur[2].append(line)
    if cur is not None:
        topics.append(tuple(cur))
    if not started:
        raise ConvError(f'{fname}: no topic headings found')
    return topics

def convert_topic(topic_id, title, body_lines, topic_level, stats, ctx):
    """Convert one topic body to a <section class="lesson"> block."""
    inner = convert_blocks(body_lines, stats, ctx, topic_level)
    if '⟦' in inner or '⟧' in inner:
        raise ConvError(f'{ctx}: placeholder survived conversion in {topic_id}')
    if '<script' in inner.lower():
        raise ConvError(f'{ctx}: <script> in converted topic {topic_id}')
    h2 = '<h2>%s %s</h2>' % (topic_id, inline(title, stats, ctx))
    return '<section class="lesson" data-topic="%s">\n%s\n%s\n</section>' % (topic_id, h2, inner)
