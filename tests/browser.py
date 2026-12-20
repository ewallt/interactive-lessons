"""Run against npm start with Python Playwright and Chromium installed."""
from playwright.sync_api import sync_playwright
from shutil import which

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=which('chromium'))
    for w,h in [(375,812),(1280,800)]:
        p = browser.new_page(viewport={'width':w,'height':h}, reduced_motion='reduce')
        errors = []
        p.on('pageerror', lambda e: errors.append(str(e)))
        p.goto('http://127.0.0.1:8080/')
        p.locator('a').click()
        p.wait_for_selector('#rows tr',timeout=3000)
        assert p.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert p.locator('.root text').all_text_contents() == ['1','2','3']
        assert p.locator('.root').evaluate_all('els=>els.map(el=>getComputedStyle(el).fill)') == ['rgb(255, 255, 255)','rgb(255, 224, 0)','rgb(233, 39, 49)']
        for expected in ['x ω²x ωx','ωx x ω²x','ω²x x ωx','ω²x x ωx']:
            p.click('#next')
            assert p.locator('#rows tr:last-child td').all_text_contents()[1:]==expected.split()
        p.click('#again')
        p.click('#back')
        p.click('#explore')
        for op in ['c','s1','c']:
            p.click('[data-op='+op+']')
        final = p.locator('#rows tr:last-child td').all_text_contents()[1:]
        assert final == ['ω²x','x','ωx']
        p.click('#undo')
        assert p.locator('#rows tr').count()==3
        p.click('#reset')
        p.click('[data-op=s2]')
        assert final == p.locator('#rows tr:last-child td').all_text_contents()[1:]
        p.click('#study')
        assert p.locator('#count').inner_text()=='4 / 5'
        p.emulate_media(reduced_motion='no-preference')
        p.click('#again')
        p.wait_for_timeout(1700)
        assert p.locator('#yellow').get_attribute('transform')=='translate(268 140)'
        assert not errors, errors
        print('OK',w)
        p.close()
    browser.close()
