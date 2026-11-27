# Garbanzos.org — what was on the old site (captured 2026-11-27)

Plain-English summary first, details after.

## In one paragraph
The old site (built with GoDaddy Website Builder) has **17 live pages**: 5 main pages and 12 blog posts.
One more listed page (the online store) is empty and returns "not found". `www.garbanzos.org` simply
forwards to `garbanzos.org`, so there is no second site. Of the 12 blog posts, **only 1 is original**
(the 2024–2025 Kabuli market summary). The other 11 are full copies of other publications' articles
or paid-report sales pages. Every page was saved in full, so nothing is lost if GoDaddy shuts the site off.

## Page count (checked live, every URL returned "200 OK" unless noted)
| # | Page | Address | What it says |
|---|------|---------|--------------|
| 1 | Home | `/` | "The Global Garbanzo Market in one place!" Bowl-of-chickpeas photo. "Newsletter (coming soon)" button (actually links to a YouTube video). Three teaser lines about how long CIF prices take to gather, then a "(Beta) CIF price discovery!" button to Ag.Guru. Blog carousel (7 posts, repeated). Six-photo strip (desi, black Sicilian, green, plant, kabuli, hummus). Mailing-list sign-up box. |
| 2 | About | `/about` | "We're not here to Trade. We're here to Inform." Mission: "Perfect Information" — reporting the variables that move garbanzo prices (price discovery, supply/demand, policy/tariffs, weather, currency, freight). Partners: Ag.Guru, Food Aid Project 501(c)(3), Garbanzo.news. Quotes from MMA fighters Michael Chandler and Conor McGregor. Newsletter sign-up. |
| 3 | Contact | `/contact` | Form: Name, Email, Message. "We will do our best to get back to you soon!" **No email address, phone or street address is shown anywhere on the site.** |
| 4 | Quiz 1 | `/quiz-1-1` | One embedded Typeform: "Funny Poll (copy)" (form ID `YKCOzCUx`). |
| 5 | Quiz 2 | `/quiz-2` | One embedded Typeform: "Garbanzo Trivia" (form ID `GxsRpmyH`). |
| 6–17 | Blog posts | `/f/...` | 12 posts, listed below. |
| — | Online store | `/ols/products` | **Not reachable** — returns 404 / "Invalid Widget Data". No products existed. |

### The 12 blog posts (date shown on site)
| Date | Title | Really from |
|------|-------|-------------|
| Mar 14, 2025 | Global Kabuli Chickpea Market Summary (2024-2025) | **Original Garbanzos.org content** |
| Feb 28, 2025 | Garbanzo Beans Market Overview | Copy of a paid-report sales page (The Market Intelligence), incl. their ads, phone numbers and 39 of their images |
| Dec 29, 2023 | Chickpeas Pricing Report 2024 | Just one link to IMARC Group — no text |
| Feb 8, 2023 | Chickpea prices go up ahead of Ramadan in Ctg wholesale market | The Financial Express (Bangladesh) |
| Jan 11, 2023 | Filets, chickpeas or eggs: What is the best source of protein? | El País (English edition) |
| Oct 26, 2022 | Chickpea Market Demand, Import and Export Statistics | TechBullion |
| Oct 21, 2022 | The coming chickpea shortage could affect far more than hummus | Quartz |
| Oct 18, 2022 | Demand for Chickpea Flour Rising | Maximize Market Research press release |
| Sep 2, 2022 | Ingredion invests in chickpea ingredient developer | Food Business News |
| Jul 15, 2022 | A Global Chickpea Shortage is Looming | Modern Farmer |
| Jul 11, 2022 | Global Chickpea Shortage Is Threatening to Drive Up Hummus Prices | Food & Wine |
| Apr 1, 2022 | Kabuli chickpea prices on the rise | The Western Producer |

## Navigation
Top menu: Home · About · Contact (Quiz 1 and Quiz 2 under "More"). Footer: Home · About · Contact · Quiz 1 · Quiz 2.
There is no blog index page — posts are only reachable from the home-page carousel.

## Contact details found
None published. Outside links: Ag.Guru price-discovery search, ag.guru, foodaidproject.org,
garbanzo.news (forwards to the same YouTube video), Wikipedia "Perfect information".

## Images
41 image addresses found (`images.txt`): 15 hosted on GoDaddy for this site, 26 belonging to
other websites (copied in with articles). The 10 photos the new site needs were downloaded to
`site/assets/img/`. One chart inside the Market Overview post is embedded directly in the page.

## Behind the scenes (checked live)
- Domain `garbanzos.org`: registered at GoDaddy, paid until **Jan 28, 2028**.
- DNS (the address book for the domain) is run by GoDaddy.
- **Email for garbanzos.org runs through Google** (Google mail records in GoDaddy's DNS). These must be kept.
- Google Analytics tag `G-PL9JS87N13` and a Google site-verification record exist.

## What's in this folder
- `raw/` — the original pages exactly as GoDaddy served them (HTML), plus sitemaps and the RSS feed.
- `text/` — readable text of every page and post.
- `embeds/` — the two quiz embed codes.
- `site.json` — everything in structured form (titles, dates, headings, links, images, full post content).
- `images.txt` — every image address.
- `tools/` — the scripts that produced the above (`python3 -I tools/extract.py` from this folder).
