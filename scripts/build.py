# -*- coding: utf-8 -*-
"""把 data/guide.json 注入 src/guide.template.html，生成自包含的 index.html。"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL = os.path.join(ROOT, 'src', 'guide.template.html')
DATA = os.path.join(ROOT, 'data', 'guide.json')
OUT = os.path.join(ROOT, 'index.html')


def build():
    tpl = open(TPL, encoding='utf-8', newline='').read()
    data = json.load(open(DATA, encoding='utf-8'))
    if tpl.count('__DATA__') != 1:
        raise SystemExit('template must contain exactly one __DATA__ placeholder')
    payload = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    return tpl.replace('__DATA__', payload)


def main():
    out = build()
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write(out)
    data = json.load(open(DATA, encoding='utf-8'))
    print('wrote index.html: %d bytes, ai %d / study %d / jobs %d' % (
        len(out.encode('utf-8')), len(data['ai']), len(data['study']), len(data['jobs'])))


if __name__ == '__main__':
    main()
