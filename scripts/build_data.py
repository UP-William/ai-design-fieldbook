# -*- coding: utf-8 -*-
"""由 data/fieldbook.json 与 data/site.json 重建 assets/data.js。零第三方依赖。"""
import json, os, re, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
OUT = os.path.join(ROOT, 'assets', 'data.js')


def esc(s):
    return html.escape(str(s), quote=True)


def inline(s):
    s = esc(s)
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)


def md2html(md):
    lines = md.split('\n')
    out, i = [], 0

    def flush_para(buf):
        if buf:
            out.append('<p>' + inline(' '.join(buf)) + '</p>')
            buf.clear()

    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        if s.startswith('~~~'):
            i += 1
            code = []
            while i < len(lines) and not lines[i].strip().startswith('~~~'):
                code.append(lines[i])
                i += 1
            i += 1
            out.append('<pre>' + esc('\n'.join(code)) + '</pre>')
            continue
        m = re.match(r'^(#{1,4})\s+(.*)$', s)
        if m:
            lv = len(m.group(1)) + 1
            out.append('<h%d>' % lv + inline(m.group(2)) + '</h%d>' % lv)
            i += 1
            continue
        if s.startswith('|') and i + 1 < len(lines) and re.match(r'^\|[\s:\-|]+\|$', lines[i + 1].strip()):
            head = [c.strip() for c in s.strip('|').split('|')]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')])
                i += 1
            t = ['<table><thead><tr>' + ''.join('<th>' + inline(c) + '</th>' for c in head) + '</tr></thead><tbody>']
            for r in rows:
                t.append('<tr>' + ''.join('<td>' + inline(c) + '</td>' for c in r) + '</tr>')
            t.append('</tbody></table>')
            out.append(''.join(t))
            continue
        if s.startswith('> '):
            buf = []
            while i < len(lines) and lines[i].strip().startswith('>'):
                buf.append(lines[i].strip()[1:].strip())
                i += 1
            out.append('<blockquote>' + '<br>'.join(inline(x) for x in buf) + '</blockquote>')
            continue
        if re.match(r'^[-*]\s+', s):
            buf = []
            while i < len(lines) and re.match(r'^[-*]\s+', lines[i].strip()):
                buf.append(re.sub(r'^[-*]\s+', '', lines[i].strip()))
                i += 1
            out.append('<ul>' + ''.join('<li>' + inline(x) + '</li>' for x in buf) + '</ul>')
            continue
        if re.match(r'^\d+\.\s+', s):
            buf = []
            while i < len(lines) and re.match(r'^\d+\.\s+', lines[i].strip()):
                buf.append(re.sub(r'^\d+\.\s+', '', lines[i].strip()))
                i += 1
            out.append('<ol>' + ''.join('<li>' + inline(x) + '</li>' for x in buf) + '</ol>')
            continue
        buf = [s]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r'^(#{1,4}\s|~~~|\||>|[-*]\s|\d+\.\s)', lines[i].strip()):
            buf.append(lines[i].strip())
            i += 1
        flush_para(buf)
    return '\n'.join(out)


def load(name):
    with open(os.path.join(DATA, name), encoding='utf-8') as f:
        return json.load(f)


def build():
    fb = load('fieldbook.json')
    site = load('site.json')
    docs = []
    for c in fb['chapters']:
        hay = ' '.join([c['id'], c['title'], c['sub'], c['essence']]) + ' \n' + c['body'] + '\n ' + c['group']
        docs.append({
            'id': c['id'],
            'group': c['group'],
            'facet': None,
            'title': c['title'],
            'sub': c['sub'],
            'badges': [{'t': c['group'], 'tone': 'hot'}, {'t': '第 ' + c['id'] + ' 章', 'tone': 'cool'}],
            'rows': [{'k': '一句话', 'v': c['essence']}],
            'refs': [],
            'body': md2html(c['body']),
            'hay': hay,
            'sort': {'group': c['group'], 'title': c['title']},
        })
    out = 'window.SITE = ' + json.dumps(site, ensure_ascii=False, indent=1) + ';\n'
    out += 'window.DOCS = ' + json.dumps(docs, ensure_ascii=False, indent=1) + ';\n'
    return out, docs


def main():
    out, docs = build()
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write(out)
    print('wrote assets/data.js: %d docs' % len(docs))


if __name__ == '__main__':
    main()
