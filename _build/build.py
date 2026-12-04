#!/usr/bin/env python3
"""Generates the static HTML pages for the student discount directory.

Run from anywhere:  python3 _build/build.py
Deals live in _build/deals.json. Edit CONFIG below for site-wide settings.
Folders starting with "_" are not published.
"""
import html
import json
import os
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

CONFIG = {
    # Full public URL with trailing slash, used for canonical links and the sitemap.
    "site_url": "https://someone7414.github.io/taiwan-student-deals/",
    # Buy Me a Coffee page id (buymeacoffee.com/<id>). Leave "" to hide the widget and button.
    "bmc_id": "oscarkuo",
    # AdSense publisher id like "ca-pub-1234567890123456". Leave "" until approved.
    "adsense_client": "",
    "contact_email": "",
}

SITE_ZH = "台灣學生優惠大全"
SITE_EN = "Taiwan Student Discounts"

# lucide line icons (ISC licence), 16px, stroke 1.5
ICON = {k: '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">' + v + '</svg>' for k, v in {'tech': '<path d="M20 16V7a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v9m16 0H4m16 0 1.28 2.55a1 1 0 0 1-.9 1.45H3.62a1 1 0 0 1-.9-1.45L4 16"/>', 'media': '<path d="M3 14h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-7a9 9 0 0 1 18 0v7a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3"/>', 'transport': '<path d="M8 3.1V7a4 4 0 0 0 8 0V3.1"/><path d="m9 15-1-1"/><path d="m15 15 1-1"/><path d="M9 19c-2.8 0-5-2.2-5-5v-4a8 8 0 0 1 16 0v4c0 2.8-2.2 5-5 5Z"/><path d="m8 19-2 3"/><path d="m16 19 2 3"/>', 'culture': '<path d="M10 18v-7"/><path d="M11.12 2.198a2 2 0 0 1 1.76.006l7.866 3.847c.476.233.31.949-.22.949H3.474c-.53 0-.695-.716-.22-.949z"/><path d="M14 18v-7"/><path d="M18 18v-7"/><path d="M3 22h18"/><path d="M6 18v-7"/>', 'telecom': '<rect width="14" height="20" x="5" y="2" rx="2" ry="2"/><path d="M12 18h.01"/>', 'food': '<path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2"/><path d="M7 2v20"/><path d="M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3Zm0 0v7"/>', 'travel': '<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>', 'learning': '<path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/>', 'sports': '<path d="M14.4 14.4 9.6 9.6"/><path d="M18.657 21.485a2 2 0 1 1-2.829-2.828l-1.767 1.768a2 2 0 1 1-2.829-2.829l6.364-6.364a2 2 0 1 1 2.829 2.829l-1.768 1.767a2 2 0 1 1 2.828 2.829z"/><path d="m21.5 21.5-1.4-1.4"/><path d="M3.9 3.9 2.5 2.5"/><path d="M6.404 12.768a2 2 0 1 1-2.829-2.829l1.768-1.767a2 2 0 1 1-2.828-2.829l2.828-2.828a2 2 0 1 1 2.829 2.828l1.767-1.768a2 2 0 1 1 2.829 2.829z"/>', 'gov': '<path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/>'}.items()}
CHECK = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m8.5 12 2.5 2.5 4.5-5"/></svg>'
ARROW = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7h10v10"/><path d="M7 17 17 7"/></svg>'

CATS = [
    # slug, zh, en, icon, intro zh, intro en
    ("tech", "軟體與科技", "Software & tech", ICON["tech"],
     "學生免費或打折的軟體、AI 工具與電腦：GitHub、Google、Notion、Figma、Adobe、Apple 教育價等。",
     "Free and discounted software, AI tools and computers for students: GitHub, Google, Notion, Figma, Adobe, Apple education pricing and more."),
    ("media", "影音娛樂", "Music & video", ICON["media"],
     "Spotify、Apple Music、KKBOX、YouTube Premium 學生方案與電影院學生票。",
     "Student plans for Spotify, Apple Music, KKBOX and YouTube Premium, and student cinema tickets."),
    ("transport", "交通", "Transport", ICON["transport"],
     "高鐵、台鐵大學生優惠、學生悠遊卡與 TPASS 比較。",
     "THSR and TRA college fares, the student EasyCard, and how TPASS compares."),
    ("culture", "博物館與藝文", "Museums & culture", ICON["culture"],
     "文化幣、運動幣、青年席位，以及全台博物館、美術館、動物園與觀景台的學生票價。",
     "Culture Coins, Sports Coins, youth theatre seats, and student prices at museums, galleries, zoos and observatories across Taiwan."),
    ("telecom", "電信資費", "Mobile plans", ICON["telecom"],
     "學生與青年手機資費整理。",
     "Student and youth mobile plans."),
    ("food", "餐飲外送", "Food & delivery", ICON["food"],
     "外送訂閱的學生方案與比較。",
     "Student food delivery subscriptions and how they compare."),
    ("travel", "旅遊", "Travel", ICON["travel"],
     "ISIC 國際學生證、IYTC、青年壯遊點，以及森林遊樂區與樂園學生票。",
     "ISIC student card, IYTC and Youth Travel Spots."),
    ("learning", "學習與職訓", "Learning & training", ICON["learning"],
     "線上課程、雲端學習平台與政府職訓、見習計畫。",
     "Online courses, cloud learning platforms, and government training and internships."),
    ("sports", "運動健身", "Sports & fitness", ICON["sports"],
     "運動中心、游泳池與滑冰場的學生票價。",
     "Student prices at sports centres, pools and ice rinks."),
    ("gov", "補助與學貸", "Grants & loans", ICON["gov"],
     "助學金、租金補貼、就學貸款、學費分期與青年就業補助。",
     "Financial aid, rent subsidies, student loans, tuition instalments and youth job grants."),
]
CAT = {c[0]: c for c in CATS}

with open(os.path.join(HERE, "deals.json"), encoding="utf-8") as f:
    DEALS = json.load(f)

LAST_CHECKED = max(d["checked"] for d in DEALS)


def e(s):
    return html.escape(s, quote=True)


def Z(zh, en, tag="span", cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag} lang="zh-Hant"{c}>{zh}</{tag}><{tag} lang="en"{c}>{en}</{tag}>'


def card(d):
    cat = CAT[d["cat"]]
    link = d["aff"] or d["url"]
    rel = "sponsored noopener" if d["aff"] else "noopener"
    search = " ".join([d["name_zh"], d["name_en"], d["desc_zh"], d["desc_en"], d["who_zh"], d["who_en"], cat[1], cat[2]]).lower()
    ends = d.get("ends", "")
    FREECLS = " free" if d["offer_en"] == "Free" else ""
    badges = f'<span class="badge{FREECLS}">{Z(e(d["offer_zh"]), e(d["offer_en"]))}</span>'
    if d.get("free") and d["offer_en"] != "Free":
        badges += f'<span class="badge free">{Z("免費", "Free")}</span>'
    if ends:
        badges += f'<span class="badge ends" data-ends="{ends}">{Z("截止 " + ends, "Ends " + ends)}</span>'
    return f"""<article class="deal" id="{d["id"]}" data-cat="{d["cat"]}" data-free="{1 if d.get("free") else 0}" data-ends="{ends}" data-search="{e(search)}">
  <div class="deal-top"><span class="deal-cat">{cat[3]}{Z(cat[1], cat[2])}</span><div class="badges">{badges}</div></div>
  <h3>{Z(e(d["name_zh"]), e(d["name_en"]))}</h3>
  {Z(e(d["desc_zh"]), e(d["desc_en"]), "p")}
  <p class="who"><strong>{Z("資格：", "Who: ")}</strong>{Z(e(d["who_zh"]), e(d["who_en"]))}</p>
  <div class="deal-links">
    <a class="go" href="{e(link)}" rel="{rel}" target="_blank">{Z("前往官網", "Go to offer")}{ARROW}</a>
    <a class="src" href="{e(d["source"])}" rel="noopener nofollow" target="_blank">{Z("資料來源", "Source")}</a>
    <span class="checked">{CHECK}{Z("確認於", "Checked")} {d["checked"]}</span>
  </div>
</article>"""


FILTER_UI = """
<div class="filters card">
  <label for="q" class="sr">{search_label}</label>
  <input id="q" type="search" autocomplete="off" placeholder="搜尋：Spotify、高鐵、免費… / Search">
  <div class="chips" role="group">
    {chips}
  </div>
  <div class="filter-row">
    <label class="toggle"><input type="checkbox" id="onlyFree"> {free_label}</label>
    <p class="count" id="count" aria-live="polite"></p>
  </div>
</div>
"""


def filters(show_cats):
    chips = ""
    if show_cats:
        chips = f'<button type="button" class="chip on" data-cat="">{Z("全部", "All")}</button>' + "".join(
            f'<button type="button" class="chip" data-cat="{c[0]}">{c[3]}{Z(c[1], c[2])}</button>' for c in CATS)
    return FILTER_UI.format(search_label=Z("搜尋優惠", "Search deals"), chips=chips,
                            free_label=Z("只看免費", "Free only"))


FILTER_JS = """
(function () {
  var q = document.getElementById("q"), onlyFree = document.getElementById("onlyFree");
  var cards = Array.prototype.slice.call(document.querySelectorAll(".deal"));
  var chips = Array.prototype.slice.call(document.querySelectorAll(".chip"));
  var cat = "";
  var today = new Date().toISOString().slice(0, 10);
  var soon = new Date(Date.now() + 45 * 864e5).toISOString().slice(0, 10);
  cards.forEach(function (c) {
    var end = c.getAttribute("data-ends");
    if (end && end < today) c.classList.add("expired");
    else if (end && end <= soon) c.classList.add("ending");
  });
  var params = new URLSearchParams(location.search);
  if (params.get("q")) q.value = params.get("q");
  function run() {
    var terms = q.value.toLowerCase().split(/\\s+/).filter(Boolean), n = 0;
    cards.forEach(function (c) {
      var hay = c.getAttribute("data-search");
      var ok = (!cat || c.getAttribute("data-cat") === cat) &&
        (!onlyFree.checked || c.getAttribute("data-free") === "1") &&
        terms.every(function (t) { return hay.indexOf(t) !== -1; });
      c.hidden = !ok; if (ok) n++;
    });
    document.getElementById("count").textContent = TW.t("共 " + n + " 項優惠", n + (n === 1 ? " deal" : " deals"));
  }
  chips.forEach(function (b) {
    b.addEventListener("click", function () {
      cat = b.getAttribute("data-cat");
      chips.forEach(function (x) { x.classList.toggle("on", x === b); });
      run();
    });
  });
  q.addEventListener("input", run);
  onlyFree.addEventListener("change", run);
  document.addEventListener("langchange", run);
  run();
})();
"""


# --------------------------------------------------------------------------- pages
PAGES = []


def page(slug, title_zh, title_en, desc_zh, desc_en, body, script="", kind="page"):
    PAGES.append(dict(slug=slug, title_zh=title_zh, title_en=title_en, desc_zh=desc_zh,
                      desc_en=desc_en, body=body, script=script, kind=kind))


for c in CATS:
    items = [d for d in DEALS if d["cat"] == c[0]]
    page(c[0], f"學生優惠：{c[1]}", f"Student discounts: {c[2]}", c[4], c[5],
         filters(False) + '<div class="deals">' + "".join(card(d) for d in items) + "</div>",
         FILTER_JS, kind="cat")

page(
    "about", "關於本站", "About", "台灣學生優惠大全的介紹、資料來源與聯盟連結說明。",
    "About Taiwan Student Discounts, where the data comes from, and affiliate links.",
    f"""
<div class="card explain">
  <p lang="zh-Hant">台灣學生優惠大全整理在台灣念書的學生可以用的折扣與免費方案：軟體、交通、藝文、電信、餐飲與旅遊。每一項都附上官方連結、資料來源與最後確認日期。優惠內容常會變動，申請前請以官方網站公告為準。</p>
  <p lang="en">Taiwan Student Discounts lists free and discounted offers for students in Taiwan: software, transport, culture, mobile plans, food and travel. Each listing links to the official page and a source, with the date it was last checked. Offers change often, so confirm on the official site before you sign up.</p>
  <h2>{Z("聯盟連結說明", "Affiliate links")}</h2>
  <p lang="zh-Hant">部分「前往官網」連結可能是聯盟連結：你透過連結購買時，本站可能獲得少量佣金，你付的價格不變。這不影響我們收錄哪些優惠。</p>
  <p lang="en">Some "Go to offer" links may be affiliate links: if you buy through them the site may earn a small commission at no extra cost to you. This does not affect which offers we list.</p>
  <h2>{Z("發現錯誤？", "Spotted a mistake?")}</h2>
  <p lang="zh-Hant">優惠過期或資訊有誤，歡迎告訴我們。</p>
  <p lang="en">If an offer has expired or something is wrong, please let us know.</p>
  {"<p>" + Z("聯絡我們：", "Contact: ") + CONFIG["contact_email"] + "</p>" if CONFIG["contact_email"] else ""}
</div>
""",
)

page(
    "privacy", "隱私權政策", "Privacy policy", "台灣學生優惠大全的隱私權政策。", "Privacy policy for Taiwan Student Discounts.",
    f"""
<div class="card explain">
  <h2>{Z("我們收集的資料", "What we collect")}</h2>
  <p lang="zh-Hant">本站是靜態網站，沒有會員系統，搜尋與篩選都在你的瀏覽器中完成，不會傳送到我們的伺服器。本站只會在你的瀏覽器儲存語言偏好。</p>
  <p lang="en">This is a static site with no accounts. Searching and filtering happen in your browser and are not sent to us. The site only stores your language preference in your browser.</p>
  <h2>{Z("廣告與 Cookie", "Advertising and cookies")}</h2>
  <p lang="zh-Hant">本站可能使用 Google AdSense 等第三方廣告服務。Google 等第三方供應商會使用 Cookie，根據使用者先前造訪本站或其他網站的紀錄放送廣告。使用者可前往 <a href="https://www.google.com/settings/ads" rel="noopener">Google 廣告設定</a> 停用個人化廣告，或前往 <a href="https://www.aboutads.info/choices/" rel="noopener">aboutads.info</a> 停用第三方供應商的 Cookie。詳情請參考 <a href="https://policies.google.com/technologies/ads" rel="noopener">Google 廣告政策</a>。</p>
  <p lang="en">This site may show ads from third parties such as Google AdSense. Google and other vendors use cookies to serve ads based on your previous visits to this and other websites. You can opt out of personalised ads in <a href="https://www.google.com/settings/ads" rel="noopener">Google Ads Settings</a> or opt out of third-party vendor cookies at <a href="https://www.aboutads.info/choices/" rel="noopener">aboutads.info</a>. See <a href="https://policies.google.com/technologies/ads" rel="noopener">how Google uses data in ads</a>.</p>
  <h2>{Z("聯盟連結與外部網站", "Affiliate links and other sites")}</h2>
  <p lang="zh-Hant">本站可能包含聯盟連結與贊助連結（例如 Buy Me a Coffee）。點擊聯盟連結後，對方網站可能使用 Cookie 記錄這次推薦。這些網站有各自的隱私權政策。</p>
  <p lang="en">This site may contain affiliate links and support links such as Buy Me a Coffee. When you follow an affiliate link, that site may use cookies to record the referral. Those sites have their own privacy policies.</p>
  <p class="hint">{Z("最後更新：", "Last updated: ")}{date.today().isoformat()}</p>
</div>
""",
)


# --------------------------------------------------------------------------- layout
def layout(p, prefix):
    is_home = p["slug"] == ""
    nav = "".join(
        f'<a href="{prefix}{c[0]}/"{" aria-current=page" if c[0] == p["slug"] else ""}>{c[3]}{Z(c[1], c[2])}</a>'
        for c in CATS
    )
    url = CONFIG["site_url"] + (p["slug"] + "/" if p["slug"] else "")
    title = f'{p["title_zh"]} | {SITE_ZH}' if not is_home else f"{SITE_ZH}：軟體、交通、藝文學生折扣整理 | {SITE_EN}"
    adsense_head = (
        f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={CONFIG["adsense_client"]}" crossorigin="anonymous"></script>'
        if CONFIG["adsense_client"] else "<!-- AdSense: set adsense_client in _build/build.py once approved -->"
    )
    bmc = (
        f'<script data-name="BMC-Widget" data-cfasync="false" src="https://cdnjs.buymeacoffee.com/1.0.0/widget.prod.min.js" '
        f'data-id="{CONFIG["bmc_id"]}" data-description="Support this site on Buy Me a Coffee" data-message="" '
        f'data-color="#5F7FFF" data-position="Right" data-x_margin="18" data-y_margin="18"></script>'
        if CONFIG["bmc_id"] else ""
    )
    support = (
        f'<div class="card support">{Z("這份整理幫你省到錢了嗎？請我喝杯咖啡，支持我持續更新優惠。", "Did this list save you money? Buy me a coffee to keep it up to date.", "p")}'
        f'<a class="bmc" href="https://www.buymeacoffee.com/{CONFIG["bmc_id"]}" rel="noopener" target="_blank">Buy me a coffee</a></div>'
        if CONFIG["bmc_id"] else ""
    )
    ld = {
        "@context": "https://schema.org",
        "@type": "WebSite" if is_home else ("CollectionPage" if p["kind"] == "cat" else "WebPage"),
        "name": p["title_zh"], "alternateName": p["title_en"],
        "url": url, "inLanguage": ["zh-TW", "en"], "description": p["desc_zh"],
    }
    updated = (f'<p class="updated">{CHECK}{Z("資料最後確認", "Last checked")} {LAST_CHECKED}</p>'
               if p["kind"] in ("cat", "home") else "")
    return f"""<!DOCTYPE html>
<html lang="zh-Hant-TW" data-lang="zh">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#f5f2ff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#100c1e" media="(prefers-color-scheme: dark)">
<title>{title}</title>
<meta name="description" content="{e(p["desc_zh"])} {e(p["desc_en"])}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(p["title_zh"])}">
<meta property="og:description" content="{e(p["desc_zh"])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22><rect fill=%22%236a3cf0%22 width=%2224%22 height=%2224%22 rx=%226%22/><g fill=%22none%22 stroke=%22%23fff%22 stroke-width=%222%22 stroke-linecap=%22round%22><path d=%22M16.5 7.5l-9 9%22/><circle cx=%228%22 cy=%228%22 r=%221.75%22/><circle cx=%2216%22 cy=%2216%22 r=%221.75%22/></g></svg>">
<link rel="stylesheet" href="{prefix}assets/style.css">
<script src="{prefix}assets/site.js"></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{adsense_head}
</head>
<body>
<header class="site"><div class="wrap">
  <a class="brand" href="{prefix or './'}"><svg class="mark" viewBox="0 0 24 24" aria-hidden="true"><rect width="24" height="24" rx="6"/><g fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M16.5 7.5l-9 9"/><circle cx="8" cy="8" r="1.75"/><circle cx="16" cy="16" r="1.75"/></g></svg>{Z("台灣學生<span>優惠大全</span>", "Taiwan Student <span>Discounts</span>")}</a>
  <button class="lang-toggle" type="button" aria-label="切換語言 Switch language"><span class="seg-zh">中</span><span class="seg-en">EN</span></button>
</div></header>
<div class="wrap">
<nav class="tools">{nav}</nav>
<main>
<h1>{Z(p["title_zh"], p["title_en"])}</h1>
<p class="lead">{Z(p["desc_zh"], p["desc_en"])}</p>
{updated}
{p["body"]}
<div class="ad-slot"><!-- ad unit goes here once AdSense is approved --></div>
{support}
</main>
</div>
<footer class="site"><div class="wrap">
  <a href="{prefix}about/">{Z("關於本站", "About")}</a> · <a href="{prefix}privacy/">{Z("隱私權政策", "Privacy")}</a>
  <p>{Z("優惠內容依各官方網站公告為準，本站僅整理資訊。部分連結可能為聯盟連結。", "Offers are set by each provider; check the official site. Some links may be affiliate links.")}</p>
</div></footer>
{"<script>" + p["script"] + "</script>" if p["script"] else ""}
{bmc}
</body>
</html>
"""


def home():
    n_free = sum(1 for d in DEALS if d.get("free"))
    body = filters(True) + '<div class="deals">' + "".join(card(d) for d in DEALS) + "</div>"
    return dict(slug="", kind="home", title_zh=SITE_ZH, title_en=SITE_EN,
                desc_zh=f"在台灣當學生能省多少？整理 {len(DEALS)} 項學生優惠（{n_free} 項免費）：GitHub、Spotify、高鐵台鐵、文化幣、ISIC 國際學生證等，附官方連結與最後確認日期。",
                desc_en=f"{len(DEALS)} student discounts in Taiwan ({n_free} free): GitHub, Spotify, high-speed rail, Culture Coins, ISIC and more, with official links and the date each was last checked.",
                body=body, script=FILTER_JS)


def main():
    for p in PAGES:
        d = os.path.join(ROOT, p["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(layout(p, "../"))
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(layout(home(), ""))
    urls = [CONFIG["site_url"]] + [CONFIG["site_url"] + p["slug"] + "/" for p in PAGES]
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        f.writelines(f"  <url><loc>{u}</loc><lastmod>{LAST_CHECKED}</lastmod></url>\n" for u in urls)
        f.write("</urlset>\n")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {CONFIG['site_url']}sitemap.xml\n")
    print("built", len(PAGES) + 1, "pages,", len(DEALS), "deals")


if __name__ == "__main__":
    main()
