"""Rebuild the redesigned homepage using destinations from the supplied original.

BeautifulSoup is an existing authoring dependency, not a website dependency.
"""
from pathlib import Path
from html import escape
from urllib.parse import urljoin, urlparse
import json
import re
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path('/home/ronald/.codex/attachments/04fb51b5-9501-4f04-804f-a04a17d7329a/Pasted text.txt')
soup = BeautifulSoup(SOURCE.read_text(), 'html.parser')
BASE = 'https://kiambu.go.ke/'
e = lambda value: escape(str(value), quote=True)
text = lambda node: ' '.join(node.get_text(' ', strip=True).split())
used = set()


def link(label, href, css=''):
    if not href or href == '#':
        return f'<span class="unavailable">{e(label)} <small>(link unavailable on original site)</small></span>'
    href = urljoin(BASE, href)
    assert urlparse(href).scheme in ('https', 'http', 'tel', 'mailto'), href
    used.add(href)
    target = ' target="_blank" rel="noopener noreferrer"' if href.startswith(('http:', 'https:')) else ''
    extra = '<span class="sr-only"> (opens in a new tab)</span>' if target else ''
    return f'<a href="{e(href)}" class="{css}"{target}>{e(label)}{extra}</a>'


def nav_item(li):
    a = li.find('a', recursive=False)
    children = li.find('ul', recursive=False)
    if children:
        return f'<details class="nav-group"><summary>{e(text(a))}</summary><ul class="nav-list">' + ''.join('<li>'+nav_item(x)+'</li>' for x in children.find_all('li', recursive=False)) + '</ul></details>'
    if text(a) == 'Home':
        return '<a href="#top">Home</a>'
    return link(text(a), a.get('href'))


nav = ''.join(nav_item(li) for li in soup.select('ul.nav--header > li'))
quick = []
for block in soup.select('.qlinks'):
    a = block.find_parent('a')
    quick.append(link(text(block), a['href'], 'button button-outline'))

# The three original lists preserve exact titles and PDF destinations.
lists = []
manifest = {'source': 'Supplied original homepage HTML; content also matched live homepage on 14 December 2026',
            'search': {'action': BASE, 'method': 'get', 'query': 's'}, 'lists': {}}
for title, section_id, more in [('Tenders','tenders','cgk-tenders/'), ('Public Notices','public-notices','bills-acts/'), ('Job Openings','jobs','career-jobs/')]:
    heading = soup.find('h3', string=lambda s: s and s.strip() == title)
    entries = []
    seen = set()
    manifest['lists'][title] = []
    for a in heading.parent.find_all('a', href=True):
        href = a['href']
        if href in seen:
            continue
        seen.add(href)
        span = a.parent.find('span')
        raw_date = text(span).replace('Closing Date:', '').strip() if span else ''
        date = ('Closing date: '+raw_date) if raw_date else ('Closing date not listed - check the PDF' if title == 'Tenders' else 'Official county document')
        manifest['lists'][title].append({'title': text(a), 'href': href, 'date': raw_date})
        entries.append('<li>'+link(text(a), href, 'document-title')+f'<p class="small">PDF · {e(date)}</p></li>')
    lists.append(f'<section class="listing panel" id="{section_id}"><h2>{e(title)}</h2><ul class="document-links">'+''.join(entries)+'</ul>'+link('View all '+title.lower(), more, 'section-more')+'</section>')

departments = []
for card in soup.select('.departss'):
    a = card.find('a', href=True)
    if not a:
        continue
    img = card.find('img')
    image = f'<img src="{e(img.get("src"))}" alt="" width="400" height="180" loading="lazy" decoding="async">' if img and img.get('src') else ''
    departments.append('<li>'+image+link(text(a), a['href'])+'</li>')

news = []
for a in soup.select('a[href]'):
    if not a.find_parent('section', class_='col-sm-12 p-0'):
        continue
    card = a.find_parent('section', class_='col-sm-12 p-0')
    background = card.find(style=re.compile('background-image'))
    m = re.search(r'url\(\s*(.*?)\s*\)', background.get('style','')) if background else None
    image = f'<img src="{e(m.group(1))}" alt="" width="600" height="240" loading="lazy" decoding="async">' if m else ''
    news.append('<article class="news-item">'+image+'<h3>'+link(text(a), a['href'])+'</h3></article>')

footer_groups = []
for h in soup.select('footer h6')[:4]:
    items = ['<li>'+link(text(a), a.get('href'))+'</li>' for a in h.parent.find_all('a')]
    footer_groups.append('<section><h2>'+e(text(h))+'</h2><ul>'+''.join(items)+'</ul></section>')

contact = soup.select_one('footer a[href^="tel:"]').parent
contact_links = []
social_names = {'facebook.com':'Facebook', 'twitter.com':'X / Twitter', 'instagram.com':'Instagram (platform homepage)', 'youtube.com':'YouTube (platform homepage)'}
for a in contact.find_all('a', href=True):
    label = text(a)
    if not label:
        label = next((v for k,v in social_names.items() if k in a['href']), 'County link')
    contact_links.append('<li>'+link(label, a['href'])+'</li>')

gallery = []
for i,a in enumerate(soup.select('a.gallery_image'), 1):
    href = a['href']
    gallery.append('<li>'+link('View project photograph '+str(i), href)+'</li>')

governor = soup.find('h1')
governor_link = link('Explore the Governor\'s profile', 'governor/', 'button button-outline')
magazine = soup.find('iframe', src=re.compile('heyzine'))['src']
magazine_link = link('Open the county magazine', magazine, 'button button-outline')
newsletter_href = urljoin(BASE, soup.find('form', id='gform_2')['action'])
newsletter = link('Subscribe on the official website', newsletter_href, 'button button-primary')
downloads = link('Documents & downloads', 'our-downloads/', 'button button-outline')
contacts = link('Contact the county', 'contacts/', 'button button-primary')
official = link('Official Kiambu County website', BASE)
privacy = link('Read the original newsletter form', newsletter_href)

html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="A coursework redesign of the Kiambu County homepage preserving the original county links and documents.">
<title>Kiambu County - Homepage redesign</title><meta name="theme-color" content="#14543d"><link rel="icon" href="data:,">
<link rel="stylesheet" href="styles.css?v=20261214-live"><script type="module" src="app.mjs?v=20261214-live"></script></head>
<body><div class="prototype-notice"><div class="container">COSC 435 coursework homepage redesign · Not an official county website</div></div>
<header class="site-header" id="top"><div class="container"><a class="skip-link" href="#main-content">Skip to main content</a>
<div class="header-row"><a class="identity" href="#top"><strong>KIAMBU COUNTY</strong><span>Citizen services and county information</span></a>
<button class="menu-toggle button button-outline" id="menu-toggle" type="button" aria-expanded="false" aria-controls="primary-navigation" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg><span>Menu</span></button>
<nav class="primary-navigation" id="primary-navigation" aria-label="County navigation">{nav}</nav></div></div></header>
<main id="main-content" tabindex="-1"><section class="introduction"><div class="container"><h1>County services, easier to find.</h1>
<p class="intro-description">Find county services, tenders, public notices, jobs and department information.</p>
<form class="search-form" id="search-form" role="search" action="https://kiambu.go.ke/" method="get" target="_blank">
<label for="service-search">Search the Kiambu County website</label><div class="search-controls"><input id="service-search" name="s" type="search" placeholder="Search services or information" required maxlength="200"><button class="button button-primary" type="submit">Search</button></div><p class="small search-explanation">Search results open on the official county website in a new tab.</p></form>
<nav class="quick-links" aria-label="Quick county links">{''.join(quick)}</nav></div></section>
<div class="page-content container"><section class="service-entry panel" id="services"><div><h2>Find a county service</h2><p>Go directly to a department or get help from the county.</p></div>
<nav class="service-shortcuts" aria-label="Popular services">{link('Health services','departments/health-services/','button button-outline')}{link('Education and social services','departments/education-gender-culture-social-services/','button button-outline')}{link('Water and environment','departments/water-environment-natural-resources/','button button-outline')}{contacts}<a class="button button-outline" href="#departments">All departments</a></nav></section>
<div class="official-listings" id="notices">{''.join(lists)}</div>
<section class="panel resource-section" id="documents"><h2>Documents and downloads</h2><p>Open the original county documents, bills, acts and public finance information.</p><div class="quick-links">{downloads}{link('Bills & acts','bills-acts/','button button-outline')}{link('Public finance documents','pfm-documents/','button button-outline')}</div><p class="small">Document links in the lists above open the original PDFs. Missing dates are marked rather than invented.</p></section>
<section class="panel governor-section" id="governor"><div><h2>{e(text(governor))}</h2><p>Governor, Kiambu County</p><p>Read the Governor's profile and county leadership information.</p></div>{governor_link}</section>
<section class="panel" id="news"><div class="section-heading"><h2>News &amp; events</h2>{link('View all news','news-events/','section-more')}</div><div class="news-grid">{''.join(news)}</div><div class="magazine-row"><h3>The Kiambu Report</h3>{magazine_link}<details><summary>Read the magazine here</summary><iframe data-src="{e(magazine)}" title="The Kiambu Report county magazine" width="100%" height="500" loading="lazy" allowfullscreen></iframe></details></div></section>
<section class="panel" id="departments"><h2>Our departments</h2><p>Choose a department to open its original county page.</p><ul class="department-grid">{''.join(departments)}</ul></section>
<section class="panel newsletter-section" id="newsletter"><h2>Subscribe to the county newsletter</h2><p>Receive county updates using the original newsletter form.</p>{newsletter}<p class="small">The county website handles your name, email address and CAPTCHA. This redesign does not collect or store subscription details.</p></section>
<section class="panel" id="gallery"><h2>Project gallery</h2><details><summary>View county project photographs</summary><ul class="gallery-links">{''.join(gallery)}</ul></details></section>
<section class="help-section panel" id="help"><h2>Contact and help</h2><ul class="contact-links">{''.join(contact_links[:3])}</ul><p>For current notices and updates, visit the {official}.</p></section>
</div></main><footer class="site-footer"><div class="container"><div class="footer-grid">{''.join(footer_groups)}</div><section class="footer-social"><h2>Contact and social links</h2><ul class="contact-links">{''.join(contact_links)}</ul></section>
<div id="remaining-links"></div><details class="footer-disclosure"><summary>About this redesign, accessibility and privacy</summary><p>An independent COSC 435 homepage redesign. County pages and PDFs remain on their original websites; links open in a new tab. Navigation uses labelled controls and visible keyboard focus. This is not an accessibility certification.</p><p>Content was taken from the supplied original homepage. It is not automatically updated. Check the county website before relying on deadlines or vacancies. Search is submitted to the county; newsletter registration continues on the county website. No personal information is stored by this homepage.</p></details><p class="small">Kiambu County homepage redesign · COSC 435 CAT 1 · Original website content and destinations retained.</p></div></footer></body></html>'''

# Preserve any original destination not represented by the named sections above.
remaining = []
seen = set()
for a in soup.find_all('a', href=True):
    href = urljoin(BASE, a['href'])
    if a['href'] == '#' or urlparse(href).scheme not in ('http','https','tel','mailto'):
        continue
    if href in used or href in seen:
        continue
    seen.add(href)
    remaining.append('<li>'+link(text(a) or urlparse(href).netloc, href)+'</li>')
extra = '<details class="footer-disclosure"><summary>Additional original links</summary><ul>'+''.join(remaining)+'</ul></details>' if remaining else ''
html = html.replace('<div id="remaining-links"></div>', extra)
if not gallery:
    html = re.sub(r'<section class="panel" id="gallery">.*?</section>', '', html, flags=re.S)
manifest['originalDestinations'] = sorted({urljoin(BASE, a['href']) for a in soup.find_all('a', href=True)
    if a['href'] != '#' and urlparse(urljoin(BASE, a['href'])).scheme in ('http', 'https', 'tel', 'mailto')})
(ROOT/'prototype/index.html').write_text(html)
(ROOT/'docs/official-link-manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
print('Restored:',len(used),'original/existing destinations;',len(departments),'departments;',len(news),'news items;',len(gallery),'gallery links')
