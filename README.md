# 台灣學生優惠大全 · Taiwan Student Discounts

A bilingual (zh-TW / English) directory of student discounts in Taiwan: software, music and video,
transport, museums and culture, mobile plans, food delivery and travel. Each listing links to the
official page and a source, with a "last checked" date. Live at https://someone7414.github.io/taiwan-student-deals/ .

## Edit
- Deals live in `_build/deals.json`. Each entry has `cat` (tech, media, transport, culture, telecom, food, travel),
  zh/en text, `url` (official page), `source`, `checked` (YYYY-MM-DD), optional `ends` (offer end date: the card is
  highlighted 45 days before and hidden after it), `free`, and `aff`.
- Site settings (URL, Buy Me a Coffee id, AdSense id, contact email) are in `CONFIG` at the top of `_build/build.py`.
- Push to `main`; GitHub Actions builds and deploys. Run `python3 _build/build.py` to preview locally.

## Affiliate links
Put a tracked link in an entry's `aff` field and the "Go to offer" button uses it with `rel="sponsored"`.
`aff_note` says which listings have a program worth joining (Adobe via Impact, Notion, Uber Eats, Apple, ISIC).
Nothing has been signed up for yet.

## Upkeep
Re-check each listing every few months and update `checked`. Deals with an `ends` date disappear automatically
once expired; refresh yearly ones (Culture Coins, Sports Coins, Apple Back to School, THSR/TRA student fares).
