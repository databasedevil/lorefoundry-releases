import re, html
INLINE = re.compile(r'\*\*(.+?)\*\*|`(.+?)`|\{([^{}\s][^{}]*)\}')
def keys(k):
    out = []
    for part in re.split(r'(\s*/\s*|\s+)', k):
        p = part.strip()
        if not p or p == '/' or p.startswith('(') or p.endswith(')') or p in ('a', 'in', 'note'):
            out.append(html.escape(part)); continue
        caps = p.split('+') if p != '+' else ['+']
        if p.endswith('++'): caps = p[:-2].split('+') + ['+']
        out.append('<span class="keys">' + '<span class="plus">+</span>'.join('<kbd>%s</kbd>' % html.escape(c) for c in caps if c) + '</span>')
    return ''.join(out)
def inline(t):
    out, last = [], 0
    for m in INLINE.finditer(t):
        out.append(html.escape(t[last:m.start()], quote=False))
        if m.group(1) is not None: out.append('<strong>%s</strong>' % html.escape(m.group(1), quote=False))
        elif m.group(2) is not None: out.append('<code>%s</code>' % html.escape(m.group(2), quote=False))
        else: out.append(keys(m.group(3)))
        last = m.end()
    out.append(html.escape(t[last:], quote=False))
    return ''.join(out)
def to_html(body):
    out, para, ul = [], [], False
    def flush():
        nonlocal para
        if para:
            text = ' '.join(para)
            m = re.fullmatch(r'\*\*([^*]+)\*\*', text)
            out.append('<h4>%s</h4>' % html.escape(m.group(1), quote=False) if m else '<p>%s</p>' % inline(text))
            para = []
    for line in body.replace('\r\n', '\n').split('\n'):
        line = line.strip()
        if not line:
            flush()
            if ul: out.append('</ul>'); ul = False
        elif line.startswith('- '):
            flush()
            if not ul: out.append('<ul>'); ul = True
            out.append('<li>%s</li>' % inline(line[2:]))
        else:
            if ul: out.append('</ul>'); ul = False
            para.append(line)
    flush()
    if ul: out.append('</ul>')
    return '\n'.join(out)
