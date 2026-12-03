#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""统计翻译队列还剩多少条（= 英文源 × 缺失的语种数）。

用法：
    python count_missing.py          # 只输出数字，给 CI 用
    python count_missing.py -v       # 同时打印明细，给人看

被 .github/workflows/translate-chain.yml 调用，用来判断"活干完没有"。
判断口径必须和 translate.py 一致：以 docs/ 下非翻译版 .md 为英文源，
每种目标语言对应一个 <name>.<lang>.md，缺一个算一条。
"""
import os
import sys
import glob

LANGS = ['zh', 'es', 'fr', 'pt', 'ar', 'id', 'vi', 'th', 'pl', 'de', 'ru', 'tr', 'it']
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'docs')


def main():
    verbose = '-v' in sys.argv or '--verbose' in sys.argv
    sources = 0
    missing_files = 0
    missing_entries = 0
    for path in glob.glob(os.path.join(ROOT, '**', '*.md'), recursive=True):
        parts = os.path.basename(path).split('.')
        if len(parts) >= 3 and parts[-2] in LANGS:
            continue  # 这是翻译版，跳过
        sources += 1
        have = sum(1 for l in LANGS if os.path.exists(path[:-3] + '.' + l + '.md'))
        if have < len(LANGS):
            missing_files += 1
            missing_entries += len(LANGS) - have
    if verbose:
        print('英文源总数: %d' % sources)
        print('已翻齐 %d 语: %d' % (len(LANGS), sources - missing_files))
        print('仍有缺口: %d 篇' % missing_files)
        print('待翻译条目: %d' % missing_entries)
    else:
        print(missing_entries)
    return 0


if __name__ == '__main__':
    sys.exit(main())
