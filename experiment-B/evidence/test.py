from pathlib import Path
from playwright.sync_api import sync_playwright
import re, json


root = Path(__file__).resolve().parents[1]
results = {}
html = (root/'index.html').read_text(encoding='utf-8')
css = (root/'style.css').read_text(encoding='utf-8')
js = (root/'app.js').read_text(encoding='utf-8')
# In-memory browser harness: navigation to file:// and localhost was blocked by policy.
# Preserve HTML markup, inline identical CSS and move deferred JS to end of body.
document = html.replace('<link rel="stylesheet" href="style.css">', '<style>'+css+'</style>').replace('<script src="app.js" defer></script>', '').replace('</body>', '<script>'+js+'</script></body>')

def check(id, condition, evidence):
    results[id] = {'result': 'PASS' if condition else 'FAIL', 'evidence': evidence}

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    print('Chromium', browser.version)
    page = browser.new_page(viewport={'width':1440,'height':900})
    errors, requests = [], []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.on('console', lambda msg: errors.append(msg.text) if msg.type == 'error' else None)
    page.on('request', lambda req: requests.append(req.url))
    page.set_content(document)
    rows = page.locator('tbody tr:visible')
    def ids(): return rows.locator('.request-id .value').all_text_contents()
    def reset(): page.locator('#reset').click()
    check('TC01', rows.count()==10, f'{rows.count()} rows; {ids()}')
    page.locator('#search').fill('Nguyễn Minh An')
    check('TC02', ids()==['CL-001'], str(ids()))
    page.locator('#search').fill('CL-010')
    check('TC03', ids()==['CL-010'], str(ids()))
    page.locator('#search').fill('đẶNG hOÀNG pHÚC')
    first = ids(); page.locator('#search').fill('cl-007')
    check('TC04', first==['CL-003'] and ids()==['CL-007'], f'name={first}; id={ids()}')
    reset()
    service_counts={}
    for service,n in [('Thiết kế website',4),('Bảo trì website',2),('Xây dựng ứng dụng web',4)]:
        page.locator('#service').select_option(label=service)
        service_counts[service]=rows.count()
    check('TC05', list(service_counts.values())==[4,2,4], str(service_counts))
    reset(); status_counts={}
    for status,n in [('Mới',3),('Đang xử lý',4),('Hoàn thành',3)]:
        page.locator('#status').select_option(label=status); status_counts[status]=rows.count()
    check('TC06', list(status_counts.values())==[3,4,3], str(status_counts))
    reset(); page.locator('#search').fill('CL-00'); page.locator('#service').select_option(label='Bảo trì website'); page.locator('#status').select_option(label='Hoàn thành')
    check('TC07', ids()==['CL-008'], str(ids()))
    page.locator('#search').fill('không tồn tại')
    check('TC08', rows.count()==0 and page.locator('#empty').is_visible() and '0/10' in page.locator('#result-count').inner_text(), page.locator('#empty').inner_text())
    page.screenshot(path=str(root/'evidence/empty-1440.png'))
    reset(); amounts=rows.locator('.money .value').all_text_contents()
    check('TC09', len(amounts)==10 and all(re.fullmatch(r'\d{1,3}(\.\d{3})+\s₫', a) for a in amounts) and amounts[0]=='4.500.000\u00a0₫', str(amounts))
    measurements={}
    for w,h,id in [(1440,900,'TC10'),(768,1024,'TC11'),(390,844,'TC12'),(320,800,None)]:
        page.set_viewport_size({'width':w,'height':h})
        data=page.evaluate('''() => ({viewport: innerWidth, scroll: document.documentElement.scrollWidth, body: document.body.scrollWidth, out: [...document.querySelectorAll('main *, header *')].filter(e=>{if(e.closest('[hidden]')||e.closest('.sr-only')||e.classList.contains('mobile-label')&&getComputedStyle(e).display==='none'||e.closest('thead')&&innerWidth<=640)return false;const r=e.getBoundingClientRect();return r.width>0&&(r.left < -1||r.right>innerWidth+1)}).map(e=>e.tagName+'.'+e.className), controls: [...document.querySelectorAll('input,select,button')].map(e=>Math.round(e.getBoundingClientRect().height)), rows: [...document.querySelectorAll('tbody tr')].filter(e=>!e.hidden).length})''')
        measurements[w]=data
        ok=data['scroll']<=w and data['body']<=w and not data['out'] and data['rows']==10 and min(data['controls'])>=44
        if id: check(id,ok,str(data))
        if w!=320: page.screenshot(path=str(root/f'evidence/{w}.png'),full_page=True)
    check('TC13', all(d['scroll']<=w and d['body']<=w and not d['out'] for w,d in measurements.items()),str(measurements))
    page.close(); page=browser.new_page(viewport={'width':1440,'height':900})
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.on('console', lambda msg: errors.append(msg.text) if msg.type == 'error' else None)
    page.on('request', lambda req: requests.append(req.url))
    page.set_content(document)
    rows = page.locator('tbody tr:visible')
    order=[]; focus=[]
    for i in range(5):
        page.keyboard.press('Tab')
        order.append(page.evaluate('document.activeElement.id || document.activeElement.className'))
        focus.append(page.evaluate('''() => {const e=document.activeElement,s=getComputedStyle(e);return e.matches(':focus-visible') && s.outlineStyle==='solid' && parseFloat(s.outlineWidth)>=3}'''))
    # Keyboard activation of reset after setting filters.
    page.keyboard.press('Shift+Tab'); page.keyboard.press('Shift+Tab'); page.keyboard.press('Shift+Tab'); page.keyboard.type('CL-001'); keyboard_search=ids()
    page.keyboard.press('Tab'); page.keyboard.press('Tab'); page.keyboard.press('Tab'); page.keyboard.press('Enter')
    check('TC14', order==['skip-link','search','service','status','reset'] and keyboard_search==['CL-001'] and rows.count()==10, f'order={order}; keyboard search={keyboard_search}; reset count={rows.count()}')
    check('TC15', all(focus),str(focus)); page.screenshot(path=str(root/'evidence/focus-1440.png'))
    labels=page.evaluate('''() => [...document.querySelectorAll('input,select')].map(e=>({id:e.id,labels:[...e.labels].map(l=>l.textContent.trim())}))''')
    check('TC16', all(x['labels'] and x['labels'][0] for x in labels),str(labels))
    states=set(rows.locator('.status').all_text_contents())
    check('TC17', states=={'Mới','Đang xử lý','Hoàn thành'},str(sorted(states)))
    check('TC18', not errors,str(errors))
    results['TC19']={'result':'NOT RUN','evidence':f'In-memory test saw no outgoing requests: {requests}; original linked resource loading not verified. Source reviewed separately.'}
    check('TC20', all((root/f).is_file() for f in ['index.html','style.css','app.js']) and '<script src="app.js" defer></script>' in html and '<link rel="stylesheet" href="style.css">' in html,'Filesystem check: three files and correct relative references; loading not verified.')
    # Accessibility tree + no-JS fallback (additional checks, not WCAG certification).
    page.set_viewport_size({'width':390,'height':844})
    tree=page.locator('#requests').aria_snapshot()
    (root/'evidence/mobile-accessibility-tree.txt').write_text(tree,encoding='utf-8')
    nojs=browser.new_context(java_script_enabled=False).new_page(); nojs.set_content(document)
    print('No JS fallback:',nojs.locator('tbody tr:visible').count(),nojs.locator('#search').is_disabled(),nojs.locator('noscript').inner_text())
    browser.close()
print(json.dumps(results,ensure_ascii=False,indent=2))
(root/'evidence/results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
assert all(v['result']!='FAIL' for v in results.values()), 'Some tests failed'
