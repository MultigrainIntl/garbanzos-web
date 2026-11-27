"""Build the new garbanzos.org static site into ../docs (published by GitHub Pages).

Run:  python3 -I build/build.py      (from the project folder)
Reads build/report.json (the original Kabuli market report). Everything else is defined below.
Old addresses (/about, /contact, /quiz-1-1, /quiz-2, /f/<post>) keep working.
"""
import datetime, html, json, pathlib, re
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'docs'  # GitHub Pages publishes main:/docs
REPORT = json.load(open(ROOT / 'build' / 'report.json', encoding='utf-8'))  # original Garbanzos.org report (from capture/site.json)
DOMAIN = 'https://garbanzos.org'
CIF_URL = 'https://ag.guru/guest/search/c2b0e5da-51d0-4693-b1bd-f4f4e6a26033'
YEAR = 2026
e = html.escape

REPORT_SLUG = 'global-kabuli-chickpea-market-summary-2024-2025'

# Market News briefs: our own short summaries + a link to the original publisher.
# verified=True: the exact original-article link was confirmed by web search on 2026-11-27;
# otherwise we link the publisher's home page.
NEWS = [
    dict(slug='garbanzo-beans-market-overview', date='2025-02-28', title='Garbanzo Beans Market Overview',
         source='The Market Intelligence (paid report)', url='https://www.themarketintelligence.com/market-reports/garbanzo-beans-market-2117', verified=True,
         points=['Puts the global garbanzo bean market at USD 177 million in 2023, forecast to reach USD 243.2 million by 2032 (about 3.2% a year).',
                 'Growth driver named: plant-based foods — burgers, nuggets, snacks and dairy alternatives made with chickpeas.',
                 'Splits the market into Kabuli and Desi types.']),
    dict(slug='chickpeas-pricing-report-​2024​-price-trend-chart-market-analy', date='2023-12-29',
         title='Chickpeas Pricing Report 2024: Price Trend, Chart, Market Analysis',
         source='IMARC Group', url='https://www.imarcgroup.com/chickpeas-pricing-report', verified=True,
         points=['IMARC Group publishes a regularly updated chickpea price report with price trends and charts by region.']),
    dict(slug='chickpea-prices-go-up-ahead-of-ramadan-in-ctg-wholesale-market', date='2023-02-08',
         title='Chickpea prices go up ahead of Ramadan in Chattogram wholesale market',
         source='The Financial Express (Bangladesh) — Nazimuddin Shyamol',
         url='https://today.thefinancialexpress.com.bd/print/chickpea-prices-go-up-far-ahead-of-ramadan-in-ctg-wholesale-mkt-1675787606', verified=True,
         points=['Wholesale chickpea prices in Chattogram rose Tk 200–250 per maund (37.32 kg) in one week, well before Ramadan.',
                 'Early February 2023 quotes: about Tk 3,050 per maund for average quality and Tk 3,460 for high quality.',
                 'Buyers blamed traders, not supply — imports were reported as sufficient.']),
    dict(slug='filets-chickpeas-or-eggs-what-is-the-best-source-of-protein', date='2023-01-11',
         title='Filets, chickpeas or eggs: What is the best source of protein?',
         source='El País (English) — Salomé García', url='https://english.elpais.com/', verified=False,
         points=['Compares meat, fish, eggs and legumes on nutrition, health and environmental cost.',
                 'Argues land and water limits will push diets toward plant proteins such as chickpeas as world population nears 9.7 billion by 2050.']),
    dict(slug='business-newschickpea-market-demand-import-and-export-statistics', date='2022-10-26',
         title='Chickpea Market Demand, Import and Export Statistics',
         source='TechBullion (Future Market Insights data)', url='https://techbullion.com/?p=139376', verified=True,
         points=['Cites a chickpea market of about US$12.9 billion in 2022, forecast to reach US$21.8 billion by 2032 (about 5.4% a year).',
                 'Main driver given: growing vegan and plant-based demand.']),
    dict(slug='the-coming-chickpea-shortage-could-affect-far-more-than-hummus', date='2022-10-21',
         title='The coming chickpea shortage could affect far more than hummus',
         source='Quartz — Clarisa Diaz and Michelle Cheng',
         url='https://qz.com/2186993/the-coming-chickpea-shortage-could-affect-far-more-than-hummus/', verified=True,
         points=['Global chickpea supply could fall as much as 20% in 2022, per the Global Pulse Confederation.',
                 'The US imports most of its chickpeas from Canada, where production was falling as demand rose.',
                 'The Middle East and South Asia — where chickpeas are a staple — were already struggling with imports after the war in Ukraine.']),
    dict(slug='demand-for-chickpea-flour-rising', date='2022-10-18', title='Demand for Chickpea Flour Rising',
         source='Maximize Market Research (press release)',
         url='https://www.maximizemarketresearch.com/market-report/chickpea-flour-market/75467/', verified=True,
         points=['Market-research release forecasting growth in chickpea (gram / besan) flour through 2029.',
                 'Growth tied to vegan diets and gluten-free baking.']),
    dict(slug='ingredion-invests-in-chickpea-ingredient-developer', date='2022-09-02',
         title='Ingredion invests in chickpea ingredient developer',
         source='Food Business News — Keith Nunes', url='https://www.foodbusinessnews.net/', verified=False,
         points=['Ingredion took an equity stake in InnovoPro (Tel Aviv), which makes a 70% chickpea protein concentrate. Terms were not disclosed.',
                 'A sign of large food-ingredient companies betting on chickpea protein.']),
    dict(slug='a-global-chickpea-shortage-is-looming', date='2022-07-15', title='A Global Chickpea Shortage is Looming',
         source='Modern Farmer — Shea Swenson', url='https://modernfarmer.com/2022/07/chickpea-shortage/', verified=True,
         points=['Chickpea crop yields were expected to fall as much as 20% in 2022.',
                 'Causes: weather, the war in Ukraine (Russia and Ukraine are exporters), fertilizer shortages and shipping backlogs.']),
    dict(slug='global-chickpea-shortage-is-threatening-to-drive-up-hummus-prices', date='2022-07-11',
         title='Global Chickpea Shortage Is Threatening to Drive Up Hummus Prices',
         source='Food & Wine — Mike Pomranz', url='https://www.foodandwine.com/', verified=False,
         points=['Reuters reported global chickpea supply could drop up to 20% (Global Pulse Confederation).',
                 'Russia normally exports about 200,000–250,000 tonnes a year; the war disrupted it.',
                 'The US — the 4th-largest exporter — had also cut production after poor weather and farmers switching crops.']),
    dict(slug='kabuli-chickpea-prices-on-the-rise', date='2022-04-01', title='Kabuli chickpea prices on the rise',
         source='The Western Producer — Sean Pratt', url='https://www.producer.com/', verified=False,
         points=['Kabuli prices climbed quickly after Russia invaded Ukraine; Russian supply had been holding prices down earlier in the 2021-22 season.',
                 'Canadian processors (Moose Jaw, Sask.) reported the jump.']),
]

TYPES = [
    ('kabuli.jpg', 'Kabuli', 'Large and cream-coloured. The main export type, sold by caliber (7mm to 12mm+).'),
    ('desi.jpg', 'Desi', 'Small, dark and rough-skinned. Most of India’s crop; split for chana dal and besan flour.'),
    ('green.jpg', 'Green', 'Harvested young, or green-seeded varieties. Fresh and specialty markets.'),
    ('black-sicilian.jpg', 'Black (Sicilian)', 'Heirloom black chickpea. Small niche, premium price.'),
    ('plant.jpg', 'The crop', 'A cool-season pulse. Weather drives big yield swings year to year.'),
    ('hummus.jpg', 'End use', 'Hummus, snacks, flour and plant protein drive consumer demand.'),
]

NAV = [('', 'Home'), ('news/', 'Market News'), (f'f/{REPORT_SLUG}/', 'Market Report'), ('about/', 'About'), ('contact/', 'Contact')]


def fmt_date(iso):
    return datetime.date.fromisoformat(iso).strftime('%B %-d, %Y')


def page(path, title, body, desc, active=''):
    """Wrap body in the shared layout. path is the URL path ('/' or '/about/')."""
    depth = len([p for p in path.split('/') if p])
    rel = '../' * depth or './'
    links = ''.join(f'<a href="{rel}{h}"' + (' aria-current="page"' if active == lbl else '') + f'>{lbl}</a>' for h, lbl in NAV)
    full_title = 'Garbanzos.org — The Global Garbanzo Market in one place' if title == 'Garbanzos.org' else f'{title} | Garbanzos.org'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{DOMAIN}{quote(path)}">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{DOMAIN}/assets/img/hero-bowl.jpg">
<link rel="icon" href="{rel}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{rel}assets/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-row">
    <a class="logo" href="{rel}"><span class="logo-dot" aria-hidden="true"></span><span>Garbanzos<b>.org</b></span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="nav" id="site-nav" aria-label="Main">{links}</nav>
  </div>
</header>
<script>
document.querySelector('.menu-btn').addEventListener('click', function () {{
  var open = document.body.classList.toggle('nav-open');
  this.setAttribute('aria-expanded', open);
}});
</script>
<main id="main">
{body}
</main>
<footer class="site-foot">
  <div class="wrap foot-grid">
    <div>
      <p class="foot-brand">Garbanzos.org</p>
      <p>Independent information on the global garbanzo (chickpea) market. We're not here to trade — we're here to inform.</p>
    </div>
    <div>
      <p class="foot-h">Site</p>
      <p><a href="{rel}news/">Market News</a><br><a href="{rel}f/{REPORT_SLUG}/">Market Report</a><br><a href="{rel}about/">About</a><br><a href="{rel}contact/">Contact</a></p>
    </div>
    <div>
      <p class="foot-h">Tools &amp; partners</p>
      <p><a href="{CIF_URL}" target="_blank" rel="noopener">CIF price discovery (Ag.Guru)</a><br><a href="https://www.foodaidproject.org/" target="_blank" rel="noopener">Food Aid Project</a><br><a href="{rel}quiz-2/">Garbanzo trivia</a> · <a href="{rel}quiz-1-1/">Poll</a></p>
    </div>
  </div>
  <div class="wrap foot-small">© {YEAR} Garbanzos.org. Summaries of third-party news link to the original publisher.</div>
</footer>
</body>
</html>
'''


def write(path, content):
    f = OUT / path.strip('/') / 'index.html'
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content, encoding='utf-8')


def news_card(n, rel):
    return f'''<article class="card news-card">
  <p class="meta"><time datetime="{n['date']}">{fmt_date(n['date'])}</time> · {e(n['source'].split(' — ')[0])}</p>
  <h3><a href="{rel}f/{n['slug']}/">{e(n['title'])}</a></h3>
  <p>{e(n['points'][0])}</p>
</article>'''


def build_home(report):
    latest = ''.join(news_card(n, './') for n in NEWS[:6])
    types = ''.join(f'<figure class="type"><img src="assets/img/{img}" alt="{e(name)} chickpeas" loading="lazy" width="900" height="600"><figcaption><strong>{e(name)}</strong> {e(txt)}</figcaption></figure>' for img, name, txt in TYPES)
    body = f'''
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-text">
      <p class="eyebrow">Garbanzos.org</p>
      <h1>The global garbanzo market in one place.</h1>
      <p class="lead">Prices, supply, trade policy and freight — the things that move chickpea markets — gathered for buyers, sellers and growers.</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="{CIF_URL}" target="_blank" rel="noopener">Get CIF prices <span class="tag">Beta</span></a>
        <a class="btn btn-ghost" href="f/{REPORT_SLUG}/">Read the 2024–25 market summary</a>
      </div>
    </div>
    <img class="hero-img" src="assets/img/hero-bowl.jpg" alt="Wooden bowl full of kabuli chickpeas" width="1600" height="1067">
  </div>
</section>

<section class="band">
  <div class="wrap why">
    <div><p class="big">Days or weeks</p><p>That's how long it can take to gather CIF prices from a handful of origins by phone and email.</p></div>
    <div><p class="big">On demand</p><p>Our partner Ag.Guru's price-discovery tool returns CIF price indications when you need them.</p></div>
    <div><p class="big">Impartial</p><p>We don't trade. We report the variables — supply, policy, currency, weather, freight — so you can decide.</p></div>
  </div>
</section>

<section class="wrap section">
  <div class="report-feature card">
    <img src="assets/img/kabuli.jpg" alt="Close-up of kabuli chickpeas" loading="lazy" width="900" height="600">
    <div class="report-body">
      <p class="eyebrow">Market report · {fmt_date(report['date'])}</p>
      <h2>Global Kabuli Chickpea Market Summary (2024–2025)</h2>
      <p>Small calibers (7–8mm) under price pressure from a record Russian crop; 9mm+ stays firm. Freight down about 40% from pandemic highs. Policy in India, Turkey and Russia is the thing to watch.</p>
      <a class="btn btn-primary" href="f/{REPORT_SLUG}/">Read the summary</a>
    </div>
  </div>
</section>

<section class="wrap section">
  <div class="section-head"><h2>Market News</h2><a href="news/">All news →</a></div>
  <div class="grid-3">{latest}</div>
</section>

<section class="wrap section">
  <div class="section-head"><h2>Know your garbanzos</h2></div>
  <div class="types">{types}</div>
</section>

<section class="wrap section">
  <div class="card cta-card">
    <h2>Talk to us</h2>
    <p>Market question, data to share, or want to hear when new reports are published?</p>
    <a class="btn btn-primary" href="contact/">Contact Garbanzos.org</a>
  </div>
</section>
'''
    write('/', page('/', 'Garbanzos.org', body, 'Chickpea (garbanzo) market news, price drivers and on-demand CIF price discovery for buyers, sellers and growers.', 'Home'))


def build_news_index():
    items = ''.join(news_card(n, '../') for n in NEWS)
    body = f'''
<section class="wrap section page-head">
  <p class="eyebrow">Market News</p>
  <h1>Chickpea market news</h1>
  <p class="lead">Short summaries of stories that moved the garbanzo market, each linking to the original publisher. For our own analysis, see the <a href="../f/{REPORT_SLUG}/">Kabuli Market Summary 2024–25</a>.</p>
</section>
<section class="wrap section"><div class="grid-3">{items}</div></section>
'''
    write('/news/', page('/news/', 'Market News', body, 'Summaries of chickpea / garbanzo market news, with links to the original publishers.', 'Market News'))


def build_news_pages():
    for n in NEWS:
        path = f'/f/{n["slug"]}/'
        pts = ''.join(f'<li>{e(p)}</li>' for p in n['points'])
        label = 'Read the original article' if n['verified'] else f'Visit {n["source"].split(" — ")[0]}'
        body = f'''
<article class="wrap narrow section">
  <p class="eyebrow"><a href="../../news/">Market News</a> · <time datetime="{n['date']}">{fmt_date(n['date'])}</time></p>
  <h1>{e(n['title'])}</h1>
  <p class="source">Source: {e(n['source'])}</p>
  <h2 class="h-small">Key points</h2>
  <ul class="points">{pts}</ul>
  <p><a class="btn btn-primary" href="{e(n['url'])}" target="_blank" rel="noopener">{e(label)} ↗</a></p>
  <p class="note">Summary written by Garbanzos.org. The full article belongs to its publisher.</p>
  <hr>
  <p><a href="../../news/">← All market news</a></p>
</article>
'''
        write(path, page(path, n['title'], body, n['points'][0], 'Market News'))


def build_report(report):
    path = f'/f/{REPORT_SLUG}/'
    # Use our own copy of the cover image (not GoDaddy's), drop the caption that repeats the title,
    # and make section titles real headings.
    report = dict(report)
    report['html'] = re.sub(r'<figure>.*?</figure>',
                            '<img class="wide" src="../../assets/img/cartoon.jpg" alt="Cartoon garbanzo, Garbanzos.org market report" width="800" height="533">',
                            report['html'], count=1, flags=re.S)
    report['html'] = re.sub(r'<h4><strong>(.*?)</strong></h4>', r'<h2>\1</h2>', report['html'])
    body = f'''
<article class="wrap narrow section prose">
  <p class="eyebrow">Market report · <time datetime="{report['date']}">{fmt_date(report['date'])}</time></p>
  <h1>Global Kabuli Chickpea Market Summary (2024–2025)</h1>
  {report['html']}
  <div class="card cta-card">
    <h2>Need current prices?</h2>
    <p>Get on-demand CIF price indications through our partner Ag.Guru.</p>
    <a class="btn btn-primary" href="{CIF_URL}" target="_blank" rel="noopener">Get CIF prices <span class="tag">Beta</span></a>
  </div>
</article>
'''
    write(path, page(path, 'Global Kabuli Chickpea Market Summary (2024–2025)', body,
                     'Kabuli chickpea prices, supply chain, demand and trade policy by origin for 2024–2025.', 'Market Report'))


def build_about():
    body = f'''
<section class="wrap narrow section prose">
  <p class="eyebrow">About us</p>
  <h1>We're not here to trade. We're here to inform.</h1>
  <img class="wide" src="../assets/img/combine.jpg" alt="Combine harvesting a pulse crop at sunset" width="1200" height="800" loading="lazy">
  <p>Michael Chandler, the three-time Bellator lightweight champion, once said, "I'm not here for a long time… I'm here for a good time!" Conor McGregor, the first two-weight UFC champion, put it differently: "We're not here to take part, we're here to take over!" Commodity professionals take some version of one of these two points of view.</p>
  <p>Whichever yours is, we all need the advantage that comes from reliable <strong>information</strong>, <strong>decision support</strong> and on-demand <strong>price discovery</strong>.</p>
  <p>Garbanzos.org was born from the economics idea of <a href="https://en.wikipedia.org/wiki/Perfect_information" target="_blank" rel="noopener">"perfect information"</a>: the best information available, so you can make the most skilful decisions. As McGregor also said: "Timing beats speed. Precision beats power."</p>
  <h2>What we cover</h2>
  <p>We track and report the variables that move the price and direction of garbanzo markets:</p>
  <ul>
    <li>On-demand price discovery (CIF)</li>
    <li>Supply and demand numbers</li>
    <li>Policy and tariff changes</li>
    <li>Weather, currency and freight</li>
  </ul>
  <p>Once understood, these create clarity and lead to action.</p>
  <h2>Who we work with</h2>
  <p>We partner with the global trade, respected agricultural researchers and writers, and <a href="https://ag.guru/" target="_blank" rel="noopener">Ag.Guru</a>, an innovative price-management and food-security program. We aim to report impartially on what is valuable to your business, and to strengthen food and economic security through decision support.</p>
  <p>We support our sponsoring nonprofit, the <a href="https://www.foodaidproject.org/" target="_blank" rel="noopener">Food Aid Project</a>, a 501(c)(3) with the same mission: <em>food and economic security through decision support.</em></p>
  <img class="wide" src="../assets/img/diversity.jpg" alt="Many chickpea varieties in different colours and sizes" width="1200" height="720" loading="lazy">
  <div class="card cta-card">
    <h2>Be part of it</h2>
    <p>Read our <a href="../news/">market news</a>, use <a href="{CIF_URL}" target="_blank" rel="noopener">CIF price discovery</a>, and tell us what you see in your market.</p>
    <a class="btn btn-primary" href="../contact/">Get in touch</a>
  </div>
</section>
'''
    write('/about/', page('/about/', 'About', body, 'Garbanzos.org reports the variables that move chickpea prices: supply, demand, policy, weather, currency and freight.', 'About'))


def build_contact():
    body = '''
<section class="wrap narrow section">
  <p class="eyebrow">Contact</p>
  <h1>Contact Garbanzos.org</h1>
  <p class="lead">Send a message or ask a market question. We'll do our best to get back to you soon.</p>
  <form class="form card" id="contact-form" method="post" action="" data-endpoint="">
    <label>Name <input name="name" required autocomplete="name"></label>
    <label>Email <input name="email" type="email" required autocomplete="email"></label>
    <label>Message <textarea name="message" rows="6" required></textarea></label>
    <button class="btn btn-primary" type="submit">Send</button>
    <p class="form-status" role="status" hidden></p>
  </form>
</section>
<script>
// The form needs a delivery address before launch (data-endpoint). Until then it says so instead of failing silently.
document.getElementById('contact-form').addEventListener('submit', function (ev) {
  var f = ev.target, s = f.querySelector('.form-status');
  if (!f.dataset.endpoint) { ev.preventDefault(); s.hidden = false; s.textContent = 'This form is not connected yet. It will be before launch.'; }
});
</script>
'''
    write('/contact/', page('/contact/', 'Contact', body, 'Contact Garbanzos.org with a market question or comment.', 'Contact'))


def build_quiz(path, title, form_id, intro):
    body = f'''
<section class="wrap narrow section">
  <p class="eyebrow">Just for fun</p>
  <h1>{e(title)}</h1>
  <p class="lead">{e(intro)}</p>
  <div class="quiz card" data-tf-widget="{form_id}" data-tf-inline-on-mobile data-tf-medium="snippet"></div>
  <p class="note">Runs on Typeform. If it doesn't load, <a href="https://form.typeform.com/to/{form_id}" target="_blank" rel="noopener">open it in a new tab</a>.</p>
</section>
<script src="https://embed.typeform.com/next/embed.js" defer></script>
'''
    write(path, page(path, title, body, intro))


def build_misc():
    body = '''
<section class="wrap narrow section">
  <h1>Page not found</h1>
  <p class="lead">That page has moved or no longer exists.</p>
  <p><a class="btn btn-primary" href="/">Go to the home page</a> <a class="btn btn-ghost" href="/news/">Market News</a></p>
</section>'''
    html_404 = page('/404/', 'Page not found', body, 'Page not found').replace('href="../', 'href="/')
    (OUT / '404.html').write_text(html_404, encoding='utf-8')
    urls = ['/', '/news/', '/about/', '/contact/', '/quiz-1-1/', '/quiz-2/', f'/f/{REPORT_SLUG}/'] + [f'/f/{n["slug"]}/' for n in NEWS]
    sm = ''.join(f'<url><loc>{DOMAIN}{quote(u)}</loc></url>' for u in urls)
    (OUT / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    (OUT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
    (OUT / '.nojekyll').write_text('')


def main():
    report = REPORT
    build_home(report)
    build_news_index()
    build_news_pages()
    build_report(report)
    build_about()
    build_contact()
    build_quiz('/quiz-1-1/', 'Garbanzo Poll', 'YKCOzCUx', 'A quick, light-hearted poll about garbanzos.')
    build_quiz('/quiz-2/', 'Garbanzo Trivia', 'GxsRpmyH', 'How well do you know the world’s favourite pulse?')
    build_misc()
    print(f'built {sum(1 for _ in OUT.rglob("*.html"))} HTML pages into {OUT}')


if __name__ == '__main__':
    main()
