# Garbanzos.org rebuild — status (2026-11-27)

Separate project. Not part of multigrain-email-intelligence.

## Done
- **Capture (step 1):** all 17 live pages of garbanzos.org saved in `capture/` (raw HTML, text, structured `site.json`, images list). Read `capture/INVENTORY.md`.
- **New site (step 2):** plain HTML/CSS in `site/` (19 pages), built by `python3 -I build/build.py`. No GoDaddy links left.
  - Improvements (per GAJ, 2026-11-27: "We don't have to keep everything"): CIF price discovery up front; the one original
    report kept in full; 11 copied third-party articles replaced by short summaries linking to the publisher (copyright);
    "Know your garbanzos" section; dead ends removed (empty store, "newsletter coming soon" YouTube link, GoDaddy cookie banner).
  - All old addresses (/about, /contact, /quiz-1-1, /quiz-2, /f/<post>) still work.
- Rendered check (implementer-run, not independently verified): desktop 1280, tablet 768, phone 375; 29 internal links/images OK; no sideways scroll on phone; phone menu works.

## Open before launch
1. Contact form has no delivery address yet — it says "not connected yet" instead of failing silently. Needs GAJ: which email receives messages.
2. Both Typeform quizzes stop at Typeform's loading screen on the OLD site too — likely a Typeform account issue, not ours.
3. 4 news summaries link to the publisher's home page (exact article link not confirmed): El País, Food Business News, Food & Wine, Western Producer.
4. Independent review (ChatGPT) not yet done.

## Gate — needs GAJ's explicit yes for each
- Create GitHub repo + push · turn on GitHub Pages · change DNS at GoDaddy.

## GoDaddy facts (checked live 2026-11-27)
- Domain garbanzos.org registered at GoDaddy, paid to 2028-01-28. **Keep it.**
- DNS at GoDaddy (ns27/ns28.domaincontrol.com). Email for garbanzos.org runs through Google (MX records). **Keep DNS records.**
- Only the Website Builder plan can be cancelled. Site content is fully saved here.

## Preview
`.claude/launch.json` → "garbanzos-site" serves `site/` on http://localhost:8731
