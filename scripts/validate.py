# -*- coding: utf-8 -*-
"""校验《AI 设计方法手册》：结构、编号、文档存在性、公开边界、站点数据同步。"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data', 'fieldbook.json')
SITE = os.path.join(ROOT, 'data', 'site.json')
DOCSJS = os.path.join(ROOT, 'assets', 'data.js')
DOCS = os.path.join(ROOT, 'docs')
GROUPS = ['方法', '评测', '交付', '执行']
FORBIDDEN = ['\u798f\u5efa\u519c\u6797', '\u798f\u519c', '\u4f60\u7684', '本人姓名', '身份证', '手机号']
errors = []


def err(m):
    errors.append(m)


def main():
    if not os.path.exists(DATA):
        print('missing', DATA)
        return 1
    fb = json.load(open(DATA, encoding='utf-8'))
    site = json.load(open(SITE, encoding='utf-8'))
    chapters = fb.get('chapters', [])
    meta = fb.get('meta', {})

    if not meta.get('title'):
        err('meta.title missing')
    if not meta.get('updated'):
        err('meta.updated missing')

    ids = [c.get('id') for c in chapters]
    if len(ids) != len(set(ids)):
        err('duplicate chapter id')
    expect = ['%02d' % (i + 1) for i in range(len(chapters))]
    if ids != expect:
        err('chapter ids not sequential from 01: %s' % ids)

    for c in chapters:
        cid = c.get('id')
        for k in ('id', 'slug', 'group', 'title', 'sub', 'essence', 'body'):
            if not c.get(k):
                err('%s missing %s' % (cid, k))
        if c.get('group') not in GROUPS:
            err('%s bad group %r' % (cid, c.get('group')))
        if not re.match(r'^[a-z0-9-]+$', str(c.get('slug', ''))):
            err('%s bad slug %r' % (cid, c.get('slug')))
        if len(c.get('essence', '')) > 60:
            err('%s essence too long (%d)' % (cid, len(c.get('essence', ''))))
        body = c.get('body', '')
        if len(body) < 200:
            err('%s body too short' % cid)
        if re.search(r'<[a-zA-Z/][^>]*>', body):
            err('%s body contains HTML tag' % cid)
        doc = os.path.join(DOCS, '%s-%s.md' % (cid, c.get('slug')))
        if not os.path.exists(doc):
            err('%s docs file missing: %s' % (cid, os.path.relpath(doc, ROOT)))
        for bad in FORBIDDEN:
            if bad in body or bad in c.get('title', '') or bad in c.get('sub', ''):
                err('%s forbidden word %r' % (cid, bad))

    # site data must be regenerated from JSON
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    try:
        import build_data
        out, docs = build_data.build()
    except Exception as e:
        err('build_data failed: %s' % e)
        out = None
    if out is not None:
        if not os.path.exists(DOCSJS):
            err('assets/data.js missing')
        else:
            cur = open(DOCSJS, encoding='utf-8', newline='').read()
            if cur != out:
                err('assets/data.js out of sync; run python scripts/build_data.py')
        if len(docs) != len(chapters):
            err('docs count mismatch %d vs %d' % (len(docs), len(chapters)))

    index = os.path.join(DOCS, '00-index.md')
    readme = os.path.join(ROOT, 'README.md')
    itext = open(index, encoding='utf-8').read() if os.path.exists(index) else ''
    rtext = open(readme, encoding='utf-8').read() if os.path.exists(readme) else ''
    for c in chapters:
        name = '%s-%s.md' % (c['id'], c['slug'])
        if name not in itext:
            err('docs/00-index.md missing %s' % name)
        if name not in rtext:
            err('README missing %s' % name)

    if errors:
        print('FAILED (%d)' % len(errors))
        for e in errors:
            print(' -', e)
        return 1
    print('OK: %d chapters, %d groups, site data in sync' % (len(chapters), len(GROUPS)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
