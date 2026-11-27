"""Turn the saved garbanzos.org pages (capture/raw) into clean, structured data.

Writes:
  capture/site.json      every page: url, title, description, headings, links, images; blog posts with full article HTML
  capture/text/*.txt     plain readable text of each page
  capture/images.txt     every image the site uses (original full-size URL)
Run from the capture/ folder:  python3 -I tools/extract.py
"""
import glob, html, json, os, re, sys
from datetime import datetime
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(__file__))
from visible_text import text as visible_text  # noqa: E402

BASE = 'https://garbanzos.org'
PAGES = {  # saved file -> live URL path
    'page_home.html': '/', 'page_about.html': '/about', 'page_contact.html': '/contact',
    'page_quiz-1-1.html': '/quiz-1-1', 'page_quiz-2.html': '/quiz-2',
}
IMG_RE = re.compile(r'(?:https?:)?//img1\.wsimg\.com/isteam/(?:ip/[0-9a-f-]+|stock)/[^"\'\s)\\]+')
TZ = ZoneInfo('America/Los_Angeles')  # site shows dates in US time (matches home-page dates)


def clean_img(u):
    if u.startswith('data:'):
        return u
    u = u.split('/:/')[0]
    if u.startswith('//'):
        u = 'https:' + u
    return u


def meta(s, key):
    m = re.search(r'<meta[^>]+(?:name|property)="%s"[^>]+content="([^"]*)"' % re.escape(key), s)
    return html.unescape(m.group(1)) if m else ''


def title(s):
    m = re.search(r'<title[^>]*>(.*?)</title>', s, re.S)
    return html.unescape(m.group(1)).strip() if m else ''


def headings(s):
    out = []
    for lvl, inner in re.findall(r'<h([1-6])[^>]*>(.*?)</h\1>', s, re.S):
        t = html.unescape(re.sub(r'<[^>]+>', '', inner)).strip()
        if t and (lvl, t) not in out:
            out.append((lvl, t))
    return [{'level': int(l), 'text': t} for l, t in out]


def links(s):
    seen, out = set(), []
    for h in re.findall(r'<a[^>]+href="([^"]+)"', s):
        h = html.unescape(h)
        if h in seen or 'godaddy.com' in h or h.startswith('//img1'):
            continue
        seen.add(h); out.append(h)
    return out


def images(s):
    seen, out = set(), []
    for u in IMG_RE.findall(s):
        c = clean_img(u)
        if '/favicon/' in c or c in seen:
            continue
        seen.add(c); out.append(c)
    return out


# ---------- Draft.js (GoDaddy blog editor) -> HTML ----------
STYLE_TAG = {'BOLD': 'strong', 'ITALIC': 'em', 'UNDERLINE': 'u'}
BLOCK_TAG = {'unstyled': 'p', 'header-one': 'h2', 'header-two': 'h2', 'header-three': 'h3',
             'header-four': 'h4', 'header-five': 'h5', 'header-six': 'h6', 'blockquote': 'blockquote'}


def render_inline(block, entity_map):
    text = block['text']
    n = len(text)
    styles = [set() for _ in range(n)]
    for r in block['inlineStyleRanges']:
        for i in range(r['offset'], min(n, r['offset'] + r['length'])):
            if r['style'] in STYLE_TAG:
                styles[i].add(r['style'])
    link = [None] * n
    figures = []
    for r in block['entityRanges']:
        e = entity_map.get(str(r['key']))
        if not e:
            continue
        if e['type'] == 'LINK':
            for i in range(r['offset'], min(n, r['offset'] + r['length'])):
                link[i] = e['data'].get('url') or e['data'].get('href')
        elif e['type'] == 'IMAGE':
            figures.append(e['data'])
    out, i = [], 0
    while i < n:
        j = i
        while j < n and styles[j] == styles[i] and link[j] == link[i]:
            j += 1
        seg = html.escape(text[i:j])
        for st in sorted(styles[i]):
            seg = f'<{STYLE_TAG[st]}>{seg}</{STYLE_TAG[st]}>'
        if link[i]:
            seg = f'<a href="{html.escape(link[i])}" target="_blank" rel="noopener">{seg}</a>'
        out.append(seg)
        i = j
    return ''.join(out).replace('\n', '<br>'), figures


def figure_html(d):
    src = clean_img(d.get('src', ''))
    alt = html.escape(d.get('alt') or '')
    cap = (d.get('caption') or '').strip()
    cap_html = f'<figcaption>{html.escape(cap)}</figcaption>' if cap else ''
    return f'<figure><img src="{src}" alt="{alt}" loading="lazy">{cap_html}</figure>'


def draft_to_html(fc):
    em = fc.get('entityMap', {})
    out, open_list = [], None
    for b in fc['blocks']:
        t = b['type']
        inner, figs = render_inline(b, em)
        lst = 'ul' if t == 'unordered-list-item' else 'ol' if t == 'ordered-list-item' else None
        if open_list and lst != open_list:
            out.append(f'</{open_list}>'); open_list = None
        if lst:
            if not open_list:
                out.append(f'<{lst}>'); open_list = lst
            out.append(f'<li>{inner}</li>')
            continue
        for f in figs:
            out.append(figure_html(f))
        if t == 'atomic':
            continue
        if not b['text'].strip():
            continue
        tag = BLOCK_TAG.get(t, 'p')
        out.append(f'<{tag}>{inner}</{tag}>')
    if open_list:
        out.append(f'</{open_list}>')
    return '\n'.join(out)


def plain(fc):
    return '\n'.join(b['text'] for b in fc['blocks'] if b['text'].strip())


def main():
    os.makedirs('text', exist_ok=True)
    site = {'source': BASE, 'captured_from': 'capture/raw (saved 2026-11-27)', 'pages': [], 'posts': []}
    all_imgs = []

    for fn, path in PAGES.items():
        s = open(f'raw/{fn}', encoding='utf-8').read()
        slug = path.strip('/') or 'home'
        txt = visible_text(f'raw/{fn}')
        open(f'text/{slug}.txt', 'w').write(txt)
        imgs = images(s)
        all_imgs += imgs
        site['pages'].append({'url': BASE + path, 'path': path, 'title': title(s),
                              'description': meta(s, 'description'), 'og_image': meta(s, 'og:image'),
                              'headings': headings(s), 'links': links(s), 'images': imgs, 'text': txt})

    for fn in sorted(glob.glob('raw/page_f_*.html')):
        s = open(fn, encoding='utf-8').read()
        i = s.find('"post":{')
        post, _ = json.JSONDecoder().raw_decode(s[i + 7:])
        fc = json.loads(post['fullContent'])
        when = datetime.fromisoformat(post['date'].replace('Z', '+00:00')).astimezone(TZ)
        body = draft_to_html(fc)
        imgs = [clean_img(e['data']['src']) for e in fc.get('entityMap', {}).values() if e['type'] == 'IMAGE']
        feat = clean_img(post['featuredImage']) if post.get('featuredImage') else ''
        all_imgs += ([feat] if feat else []) + imgs
        canon = re.search(r'"canonicalUrl":"([^"]+)"', s)
        url = canon.group(1) if canon else BASE + '/f/' + post['slug']
        rec = {'url': url, 'slug': post['slug'], 'title': post['title'], 'date': when.strftime('%Y-%m-%d'),
               'date_display': when.strftime('%B %-d, %Y'), 'summary': post.get('content', ''),
               'featured_image': feat, 'images': imgs,
               'links': sorted({e['data'].get('url') for e in fc.get('entityMap', {}).values() if e['type'] == 'LINK'} - {None}),
               'html': body}
        site['posts'].append(rec)
        safe = post['slug'].encode('ascii', 'ignore').decode()
        open(f'text/post_{safe}.txt', 'w').write(post['title'] + '\n' + rec['date_display'] + '\n\n' + plain(fc))

    site['posts'].sort(key=lambda p: p['date'], reverse=True)
    seen, uniq = set(), []
    for u in all_imgs:
        if u and u not in seen:
            seen.add(u); uniq.append(u)
    web = [u for u in uniq if u.startswith('http')]
    inline = [u for u in uniq if u.startswith('data:')]
    open('images.txt', 'w').write('\n'.join(web) + '\n')
    site['inline_images_count'] = len(inline)  # charts pasted straight into posts (no web address)
    json.dump(site, open('site.json', 'w'), indent=1, ensure_ascii=False)
    print(len(site['pages']), 'pages,', len(site['posts']), 'posts,', len(web), 'web images,', len(inline), 'inline images')


if __name__ == '__main__':
    main()
