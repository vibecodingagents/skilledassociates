"""Optional refresh after python build.py. Requires Playwright and Chromium."""
from pathlib import Path
from shutil import which
from xml.etree import ElementTree
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
template = """
<style>
@font-face {font-family: DM; src: url(assets/dm.woff2)}
body {margin:0; font-family:DM,sans-serif; background:white; color:#082955}
img {width:285px; margin:60px 80px}
main {position:absolute; inset:220px 0 0; background:#082955; color:white;
      padding:0 80px; display:flex; align-items:center; border-top:10px solid #ae101b}
h1 {font-size:78px; line-height:1.1; letter-spacing:-2px; text-wrap:balance; margin:0}
aside {position:absolute; right:80px; top:93px; font-size:30px}
</style>
<img src="images/logo.png"><aside>skilledassociates.com</aside>
<main><h1></h1></main>
"""

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=which('chromium'))
    page = browser.new_page(viewport={'width': 1200, 'height': 630})
    page.route('https://cards.local/', lambda route: route.fulfill(body=template, content_type='text/html'))
    for asset in ('assets/dm.woff2', 'images/logo.png'):
        page.route('https://cards.local/' + asset, lambda route: route.fulfill(path=root / route.request.url.split('/', 3)[3]))
    page.goto('https://cards.local/')
    for loc in ElementTree.parse(root / 'sitemap.xml').findall('.//{*}loc'):
        path = loc.text.removeprefix('https://skilledassociates.com/')
        page_html = (root / path / 'index.html').read_text()
        title, image = page.evaluate("""source => {
            const doc = new DOMParser().parseFromString(source, 'text/html');
            return [doc.title.split(' | ')[0], doc.querySelector('[property="og:image"]').content];
        }""", page_html)
        page.locator('h1').evaluate('(el,title)=>el.textContent=title', title)
        page.evaluate('async()=>{await document.fonts.ready; await document.images[0].decode()}')
        assert page.locator('h1').bounding_box()['height'] < 360, title
        target = root / 'images/social' / Path(image).name
        target.parent.mkdir(exist_ok=True)
        page.screenshot(path=target, quality=92)
    browser.close()
