"""Verify a locally built page, including mobile navigation and painting order."""
import json
import os
from pathlib import Path
import random
import sys

from playwright.sync_api import sync_playwright
from build import READINGS, load, render


def expected(starts, total):
    # Independent integer arithmetic for round(length / 4.5).
    ids = []
    used = dict.fromkeys('ABCDE', 0)
    for i, (first, stop) in enumerate(zip(starts, starts[1:] + [total + 1])):
        family = 'ABCDE'[i % 5]
        count = max(1, (2 * (stop - first) + 4) // 9)
        span, extra = divmod(stop - first, count)
        for j in range(count):
            key = family + str(1 + used[family] % (4 if family == 'E' else 3))
            ids.extend([key] * (span + (j < extra)))
            used[family] += 1
    return ids


def check(browser, slug, path):
    meta, slides, starts, _ = load(slug)
    count = len(slides)
    ids = expected(starts, count)
    data = path.read_bytes()
    assert data == render(slug)
    if slug == 'god-made-manifest':
        assert data == (READINGS.parents[1] / slug / 'index.html').read_bytes()
        table = json.loads((READINGS / slug / 'expected.json').read_bytes())
        assert table == {str(i+1): v for i, v in enumerate(ids) if not i or ids[i-1] != v}
    xml = [[s.get('id'), s.get('refs'), [''.join(b.itertext()) for b in s],
            [e.text for e in s.iter('em')]] for s in slides]
    for width, height in [(320, 568), (375, 667), (430, 932), (390, 844)]:
        p = browser.new_page(viewport=dict(width=width, height=height), is_mobile=True, has_touch=True)
        errors = []
        p.on('pageerror', lambda error: errors.append(error))
        p.goto(path.as_uri())
        assert meta['title'] in p.title() and meta['author'] in p.locator('header').inner_text()
        assert p.evaluate("""Array.from(document.querySelectorAll('article'), a =>
            [a.id,a.dataset.refs,Array.from(a.children,e=>e.textContent),
             Array.from(a.querySelectorAll('em'),e=>e.textContent)])""") == xml
        assert p.evaluate('Array.from(document.images).filter(i=>i.naturalWidth).length') == 16
        overflow = p.evaluate("""Array.from(document.querySelectorAll('article')).filter(a =>
            a.scrollWidth>a.clientWidth+1 || a.lastElementChild.getBoundingClientRect().bottom >
            Math.min(innerHeight,a.getBoundingClientRect().bottom)+1).map(a=>a.id)""")
        assert not overflow, (width, overflow)
        assert p.evaluate("""Array.from(document.querySelectorAll('article.flow')).every(a=>{
            const h=a.querySelector('h2'),p=a.querySelector('p');
            return getComputedStyle(h).fontSize===getComputedStyle(p).fontSize &&
                getComputedStyle(p).display==='inline';
        })""")
        assert not errors, errors
        print(width, 'text and layout passed')
        if width != 390:
            p.close()
            continue

        def state(n):
            actual = p.evaluate("""n=>[document.querySelector('small').textContent,
                document.querySelector('select').selectedIndex,
                Array.from(document.querySelectorAll('img:not([hidden])'),i=>i.id),
                Math.round(document.querySelectorAll('article')[n-1].getBoundingClientRect().left)]""", n)
            assert actual == [f'{n} / {count}', n-1, [ids[n-1]], 0], (n, actual)

        def jump(n):
            p.locator('select').select_option(str(n-1))
            state(n)

        state(1)
        for key, seq, end in [('ArrowRight', range(2, count+1), count),
                              ('ArrowLeft', range(count-1, 0, -1), 1)]:
            for n in seq:
                p.keyboard.press(key)
                state(n)
            p.keyboard.press(key)
            state(end)
        for n in random.Random(4).sample(range(1, count+1), count):
            jump(n)
        c = p.context.new_cdp_session(p)
        for n in sorted({1, max(1, count//2)}):
            jump(n)
            for d in (1, -1):
                for i in range(11):
                    c.send('Input.dispatchTouchEvent', dict(type='touchMove' if i else 'touchStart',
                           touchPoints=[dict(x=195+d*(130-i*26), y=350)]))
                    p.wait_for_timeout(21)
                c.send('Input.dispatchTouchEvent', dict(type='touchEnd', touchPoints=[]))
                p.wait_for_timeout(550)
                state(min(count, n+1) if d == 1 else n)
        for n, x, target in [(1,60,1),(count,320,count),(1,320,min(2,count)),(count,60,max(1,count-1))]:
            jump(n)
            p.touchscreen.tap(x, 310)
            state(target)
        assert not errors, errors
        print(count, 'slides passed navigation, paintings, swipes and taps')
        p.close()


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to enable checks')
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROME'))
        check(browser, sys.argv[1], Path(sys.argv[2]).resolve())
        browser.close()
