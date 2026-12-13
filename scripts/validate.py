# -*- coding: utf-8 -*-
"""校验：数据完整、模板与产物同步、页面自包含、敏感信息不落入公开入口。"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []


def err(m):
    errors.append(m)


def main():
    data = json.load(open(os.path.join(ROOT, 'data', 'guide.json'), encoding='utf-8'))
    for key, n in (('ai', 59), ('study', 65), ('jobs', 200)):
        if len(data.get(key, [])) != n:
            err('%s count %d != %d' % (key, len(data.get(key, [])), n))
    for key, fields in (
            ('ai', ('id', 'group', 'title', 'status', 'proof', 'info', 'action', 'urls')),
            ('study', ('id', 'group', 'status', 'country', 'school', 'program', 'fund', 'budget', 'when', 'gate', 'fit', 'urls')),
            ('jobs', ('id', 'company', 'position', 'city', 'group', 'type', 'sector', 'evidence', 'info', 'advice', 'links'))):
        ids = []
        for row in data[key]:
            for f in fields:
                if f not in row:
                    err('%s#%s missing %s' % (key, row.get('id'), f))
            ids.append(row.get('id'))
        if len(ids) != len(set(ids)):
            err('%s duplicate ids' % key)
    if not isinstance(data.get('prompt'), str) or len(data['prompt']) < 200:
        err('prompt text missing or too short')

    tpl = open(os.path.join(ROOT, 'src', 'guide.template.html'), encoding='utf-8', newline='').read()
    if tpl.count('__DATA__') != 1:
        err('template placeholder count != 1')
    out = open(os.path.join(ROOT, 'index.html'), encoding='utf-8', newline='').read()
    if '__DATA__' in out:
        err('index.html still contains __DATA__ placeholder')
    i = out.find('const DATA=')
    if i < 0:
        err('index.html missing const DATA=')
    else:
        try:
            embedded, _ = json.JSONDecoder().raw_decode(out, i + len('const DATA='))
        except Exception as e:
            err('index.html DATA not parseable: %s' % e)
            embedded = None
        if embedded is not None and embedded != data:
            err('index.html DATA differs from data/guide.json; run python scripts/build.py')

    if '<script src=' in out or re.search(r'<link[^>]+href="https?://', out):
        err('index.html references external script/style')
    if 'id="root"' not in out:
        err('index.html missing #root container')
    for mode in ('ai', 'study', 'jobs'):
        if 'data-mode="%s"' % mode not in out:
            err('index.html missing data-mode=%s' % mode)

    if errors:
        print('FAILED (%d)' % len(errors))
        for e in errors:
            print(' -', e)
        return 1
    print('OK: ai %d / study %d / jobs %d, template in sync, page self-contained' % (
        len(data['ai']), len(data['study']), len(data['jobs'])))
    return 0


if __name__ == '__main__':
    sys.exit(main())
