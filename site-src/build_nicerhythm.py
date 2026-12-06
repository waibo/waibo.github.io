#!/usr/bin/env python3
"""Build nicerhythm.net Developer Hub + LocalTranslate 18-language SEO site (133 indexable URLs).

Architecture:
- https://nicerhythm.net/            : Developer Portfolio Hub (Organization + ItemList JSON-LD)
  - Links to PhotoBorder (https://photoborder.net/) and LocalTranslate (/LocalTranslate/)
  - Preserves legacy /PhotoBorder/* canonical redirects untouched
  - Keeps /LUTCamera/ untouched & excluded from sitemap/robots until public launch
- https://nicerhythm.net/LocalTranslate/ :
  - Phase 0: 18-language independent URLs (en at /LocalTranslate/, 17 other langs at /LocalTranslate/<slug>/)
    × 3 core pages (home, support, privacy) = 54 core URLs
    + renders all 126 localized WebP screenshots directly in HTML with localized alt tags
  - Phase 1: 2 browser-local interactive calculators × 18 languages = 36 tool URLs
    (mac-mlx-calculator, api-cost-calculator)
  - Phase 2: 6 blue-ocean high-intent guides + 1 hub × 6 priority languages (en/zh-Hans/zh-Hant/ja/ko/de) = 42 guide URLs
- Total in https://nicerhythm.net/sitemap.xml: 1 + 54 + 36 + 42 = 133 URLs
"""
import datetime
import html
import importlib.util
import json
import pathlib
import re

ORIGIN = "https://nicerhythm.net"
PB_ORIGIN = "https://photoborder.net"
LT_APP_ID = "1091891953"
PROVIDER_TOKEN = "1155883"
CHROME_EXT_ID = "impabinfodjobnkkamkiechgelnfkbpb"
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
TODAY = datetime.date.today().isoformat()

# Optional GSC meta verification token (updated once GSC gives verification token)
GSC_VERIFY = "y2EExum5O2TlZmv-odlHE0eJ7SC21WIg0gavEGLhMS0"
CF_BEACON_TOKEN = "09022b117e8e47c5990260512d175960"

ROOT = pathlib.Path(__file__).resolve().parent
REPO = ROOT.parent


def load_mod(path: pathlib.Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


SEO_MOD = load_mod(ROOT / "lt_seo.py", "lt_seo")
GUIDES_MOD = load_mod(ROOT / "lt_guides.py", "lt_guides")

LANGS = SEO_MOD.LANGS
GUIDE_LANGS = GUIDES_MOD.GUIDE_LANGS
GUIDE_HUB = GUIDES_MOD.GUIDE_HUB
GUIDES = GUIDES_MOD.GUIDES
TOOL_SLUGS = ["mac-mlx-calculator", "api-cost-calculator"]

CONTENT = json.loads((ROOT / "lt_content.json").read_text())

# Portfolio hub card strings for PhotoBorder & LocalTranslate
PB_CARD = {
    "zh-Hans": ("白边相框", "给照片加白边，印上拍摄参数", "为创作者与效率爱好者打造的小工具"),
    "zh-Hant": ("白邊相框", "為照片加白邊，印上拍攝參數", "為創作者與效率愛好者打造的小工具"),
    "en": ("PhotoBorder", "White borders with your shot info", "Focused macOS & iOS apps for photography and offline productivity"),
    "ja": ("フォトボーダー", "撮影情報入りの白フチ写真に", "写真とオフライン生産性のための小さなアプリ"),
    "ko": ("포토보더", "촬영 정보를 담은 흰 테두리 사진", "사진과 오프라인 생산성을 위한 작은 앱"),
    "fr": ("PhotoBorder", "Bordure blanche et infos photo", "De petites apps pour la photo et la productivité hors ligne"),
    "es": ("PhotoBorder", "Bordes blancos con datos EXIF", "Apps enfocadas en fotografía y productividad sin conexión"),
    "es-MX": ("PhotoBorder", "Bordes blancos con datos EXIF", "Apps enfocadas en fotografía y productividad sin conexión"),
    "de": ("PhotoBorder", "Weißer Rand mit Aufnahmedaten", "Fokussierte Apps für Fotografie und Offline-Produktivität"),
    "pt-BR": ("PhotoBorder", "Borda branca com dados da foto", "Apps focados em fotografia e produtividade offline"),
    "it": ("PhotoBorder", "Bordo bianco e dati di scatto", "Piccole app per fotografia e produttività offline"),
    "ru": ("PhotoBorder", "Белая рамка и данные съёмки", "Небольшие приложения для фотографии и офлайн-работы"),
    "ar": ("PhotoBorder", "إطارات بيضاء مع معلومات التصوير", "تطبيقات مركّزة للتصوير والإنتاجية دون إنترنت"),
    "th": ("PhotoBorder", "กรอบขาวพร้อมข้อมูลการถ่าย", "แอปเล็กๆ สำหรับการถ่ายภาพและการทำงานออฟไลน์"),
    "nl": ("PhotoBorder", "Witte randen met je opnamegegevens", "Doelgerichte apps voor fotografie en offline productiviteit"),
    "vi": ("PhotoBorder", "Khung trắng cùng thông số EXIF", "Ứng dụng gọn nhẹ cho nhiếp ảnh và làm việc ngoại tuyến"),
    "id": ("PhotoBorder", "Bingkai putih dengan data EXIF", "Aplikasi ringkas untuk fotografi dan produktivitas offline"),
    "tr": ("PhotoBorder", "Çekim bilgili beyaz çerçeveler", "Fotoğrafçılık ve çevrimdışı verimlilik için odaklı uygulamalar"),
}


LUT_CAMERA_CARD = {
    "zh-Hans": ("LUT 相机", "自定义 LUT 胶片与 RAW 相机"),
    "zh-Hant": ("LUT 相機", "自訂 LUT 底片與 RAW 相機"),
    "en": ("LUT Camera", "Custom LUT & RAW Film Camera"),
    "ja": ("LUT カメラ", "独自 .cube LUT・RAW リアルタイムカメラ"),
    "ko": ("LUT 카메라", "커스텀 .cube LUT 및 RAW 카메라"),
    "fr": ("LUT Camera", "Caméra LUT .cube & RAW"),
    "es": ("LUT Camera", "Cámara LUT .cube y RAW"),
    "es-MX": ("LUT Camera", "Cámara LUT .cube y RAW"),
    "de": ("LUT Camera", "Eigene .cube LUT & RAW Kamera"),
    "pt-BR": ("LUT Camera", "Câmera LUT .cube e RAW"),
    "it": ("LUT Camera", "Fotocamera LUT .cube e RAW"),
    "ru": ("LUT Camera", "Камера с LUT .cube и RAW"),
    "ar": ("LUT Camera", "كاميرا LUT .cube و RAW"),
    "th": ("LUT Camera", "กล้อง LUT .cube และ RAW สด"),
    "nl": ("LUT Camera", "Eigen .cube LUT & RAW Camera"),
    "vi": ("LUT Camera", "Camera LUT .cube & RAW"),
    "id": ("LUT Camera", "Kamera LUT .cube & RAW"),
    "tr": ("LUT Camera", "Özel .cube LUT ve RAW Kamera"),
}


def lang_slug(code: str) -> str:
    return code.lower()


def lt_prefix(code: str) -> str:
    return "/LocalTranslate/" if code == "en" else f"/LocalTranslate/{lang_slug(code)}/"


def lt_path(code: str, subpath: str = "") -> str:
    base = lt_prefix(code)
    if not subpath:
        return base
    return f"{base}{subpath.strip('/')}/"


def pb_home_url(code: str) -> str:
    return f"{PB_ORIGIN}/" if code == "en" else f"{PB_ORIGIN}/{lang_slug(code)}/"


def short_lang(code: str) -> str:
    return code.lower().replace("zh-hans", "zhcn").replace("zh-hant", "zhtw").replace("-", "")


def mac_store_url(code: str, source: str) -> str:
    ct = f"web_lt_{short_lang(code)}_{source}"[:30]
    return f"https://apps.apple.com/app/apple-store/id{LT_APP_ID}?pt={PROVIDER_TOKEN}&ct={ct}&mt=8"


def chrome_store_url(code: str, source: str) -> str:
    camp = f"lt_{short_lang(code)}_{source}"
    return f"https://chromewebstore.google.com/detail/{CHROME_EXT_ID}?utm_source=nicerhythm&utm_medium=seo&utm_campaign={camp}"


def strip_tags(s: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def extract_faqs(support_html: str) -> list[tuple[str, str]]:
    pairs = []
    pattern = re.compile(r"<h3>(.*?)</h3>\s*((?:<p[^>]*>.*?</p>\s*)+)", re.S)
    for m in pattern.finditer(support_html):
        q = strip_tags(m.group(1))
        ans = " ".join(strip_tags(p) for p in re.findall(r"<p[^>]*>(.*?)</p>", m.group(2), re.S))
        if q and ans:
            pairs.append((q, ans))
    return pairs


def json_ld_tag(obj) -> str:
    raw = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'  <script type="application/ld+json">{raw}</script>'


class NiceRhythmSite:
    def __init__(self):
        self.seo = {code: SEO_MOD.get_seo(code) for code in LANGS}
        self.sitemap_entries: list[tuple[str, str, dict[str, str] | None]] = []

    def hreflang_links(self, subpath: str, langs: list[str] | None = None) -> str:
        target = langs or LANGS
        lines = [f'  <link rel="alternate" hreflang="{c}" href="{ORIGIN + lt_path(c, subpath)}">' for c in target]
        lines.append(f'  <link rel="alternate" hreflang="x-default" href="{ORIGIN + lt_path("en", subpath)}">')
        return "\n".join(lines)

    def lang_options(self, current_code: str, subpath: str, available_langs: list[str] | None = None) -> str:
        opts = []
        for c in LANGS:
            sub = subpath if (available_langs is None or c in available_langs) else ""
            href = lt_path(c, sub)
            sel = " selected" if c == current_code else ""
            opts.append(f'<option value="{href}"{sel}>{html.escape(CONTENT[c]["label"])}</option>')
        return "".join(opts)

    def head(
        self,
        code: str,
        subpath: str,
        title: str,
        desc: str,
        json_lds: list,
        extra_scripts: str = "",
        hreflang_langs: list[str] | None = None,
        og_type: str = "website",
        og_img: str | None = None,
    ) -> str:
        canonical = ORIGIN + lt_path(code, subpath)
        t_esc = html.escape(html.unescape(title))
        d_esc = html.escape(html.unescape(desc))
        img_url = og_img or f"{ORIGIN}/LocalTranslate/img/{code}/1_overview.webp"
        ld_html = "\n".join(json_ld_tag(o) for o in json_lds)
        gsc_tag = f'\n  <meta name="google-site-verification" content="{GSC_VERIFY}">' if GSC_VERIFY else ""
        return f"""<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t_esc}</title>
  <meta name="description" content="{d_esc}">{gsc_tag}
  <link rel="canonical" href="{canonical}">
{self.hreflang_links(subpath, hreflang_langs)}
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="LocalTranslate — NiceRhythm">
  <meta property="og:title" content="{t_esc}">
  <meta property="og:description" content="{d_esc}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{img_url}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{t_esc}">
  <meta name="twitter:description" content="{d_esc}">
  <meta name="twitter:image" content="{img_url}">
  <link rel="icon" href="/LocalTranslate/icon.png">
  <link rel="apple-touch-icon" href="/LocalTranslate/icon.png">
  <link rel="stylesheet" href="/assets/style.css">
  <link rel="stylesheet" href="/LocalTranslate/site.css">
  <script defer src="/LocalTranslate/site.js"></script>{extra_scripts}
  <script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "{CF_BEACON_TOKEN}"}}'></script>
{ld_html}
</head>"""

    def shell(
        self,
        code: str,
        subpath: str,
        title: str,
        desc: str,
        main: str,
        json_lds: list,
        narrow: bool = False,
        extra_scripts: str = "",
        hreflang_langs: list[str] | None = None,
        og_type: str = "website",
        og_img: str | None = None,
    ) -> str:
        c = CONTENT[code]
        s = self.seo[code]
        rtl = ' dir="rtl"' if code == "ar" else ""
        wrap_cls = "wrap narrow" if narrow else "wrap"
        home_href = lt_prefix(code)
        tool_href = lt_path(code, "tools/mac-mlx-calculator")
        guides_href = lt_path(code, "guides") if code in GUIDE_LANGS else "/LocalTranslate/guides/"
        guides_label = GUIDE_HUB[code]["nav"] if code in GUIDE_LANGS else GUIDE_HUB["en"]["nav"]
        support_href = lt_path(code, "support")
        active_tool = ' class="active"' if subpath.startswith("tools/") else ""
        active_guides = ' class="active"' if (subpath == "guides" or subpath.startswith("guides/")) else ""
        active_sup = ' class="active"' if subpath == "support" else ""

        banner_html = ""
        if code == "en" and subpath == "":
            lang_map = {
                lc: {"url": lt_path(lc, ""), "label": self.seo[lc].get("lang_banner", f"Switch to {CONTENT[lc]['label']} →")}
                for lc in LANGS if lc != "en"
            }
            banner_html = (
                f'    <div id="lt-lang-banner" class="lang-banner" hidden '
                f'data-lang-map="{html.escape(json.dumps(lang_map, ensure_ascii=False))}">'
                f'<a href="#"></a><button type="button" aria-label="Close">&times;</button></div>\n'
            )

        return f"""<!doctype html>
<html lang="{code}"{rtl}>
{self.head(code, subpath, title, desc, json_lds, extra_scripts, hreflang_langs, og_type, og_img)}
<body>
  <div class="{wrap_cls}">
    <header class="site">
      <a class="brand" href="{home_href}"><img src="/LocalTranslate/icon.png" alt="LocalTranslate" width="28" height="28"><span>{html.escape(c["brand"])}</span></a>
      <div class="nav-right">
        <nav class="top-links" aria-label="Primary">
          <a href="{tool_href}"{active_tool}>{html.escape(s["nav_tools"])}</a>
          <a href="{guides_href}"{active_guides}>{html.escape(guides_label)}</a>
          <a href="{support_href}"{active_sup}>{html.escape(html.unescape(c["links"][0]))}</a>
        </nav>
        <select id="lt-lang-select" name="lang" class="lang-select" aria-label="Language">{self.lang_options(code, subpath, hreflang_langs)}</select>
      </div>
    </header>
{banner_html}{main}
    <footer class="site">
      <span>© 2026 <a href="/">NiceRhythm</a> · <a href="{PB_ORIGIN}/">PhotoBorder</a></span>
      <span><a href="{lt_path(code, "support")}">{html.escape(html.unescape(c["links"][0]))}</a> · <a href="{lt_path(code, "privacy")}">{html.escape(html.unescape(c["links"][1]))}</a> · <a href="{EULA}" target="_blank" rel="noopener">{html.escape(html.unescape(c["links"][2]))}</a></span>
    </footer>
  </div>
</body>
</html>
"""

    def render_lt_home(self, code: str) -> str:
        c = CONTENT[code]
        s = self.seo[code]
        mac_url = mac_store_url(code, "home")
        chr_url = chrome_store_url(code, "home")
        alts = s["shot_alts"]

        hero_shot = f'<img class="shot hero-shot" src="/LocalTranslate/img/{code}/1_overview.webp" alt="{html.escape(alts[0])}" loading="eager">'
        other_shots = "\n".join(
            f'          <img class="shot" src="/LocalTranslate/img/{code}/{fname}" alt="{html.escape(alts[idx + 1])}" loading="lazy">'
            for idx, fname in enumerate(SEO_MOD.SCREENSHOT_FILES[1:])
        )
        features_html = "\n".join(
            f'        <div class="feature"><h3>{ft}</h3><p>{fb}</p></div>'
            for ft, fb in c["features"]
        )
        tool_cards = "\n".join(
            f'        <a class="tool-card" href="{lt_path(code, "tools/" + slug)}">'
            f'<span class="badge">{html.escape(s["ui"]["badge"])}</span>'
            f'<h3>{html.escape(s["tools"][slug]["h1"])}</h3>'
            f'<p>{html.escape(s["tools"][slug]["desc"])}</p>'
            f'</a>'
            for slug in TOOL_SLUGS
        )

        guides_section = ""
        if code in GUIDE_LANGS:
            gh = GUIDE_HUB[code]
            g_cards = "\n".join(
                f'        <a class="tool-card" href="{lt_path(code, "guides/" + g["slug"])}">'
                f'<h3>{html.escape(g["locales"][code]["h1"])}</h3>'
                f'<p>{html.escape(g["locales"][code]["summary"])}</p>'
                f'<span class="guide-more">{html.escape(gh["read_more"])}</span>'
                f'</a>'
                for g in GUIDES
            )
            guides_section = f"""
      <section aria-labelledby="guides-heading">
        <div class="section-head">
          <h2 id="guides-heading"><a href="{lt_path(code, "guides")}">{html.escape(gh["h1"])}</a></h2>
          <p>{html.escape(gh["desc"])}</p>
        </div>
        <div class="tool-cards">
{g_cards}
        </div>
      </section>
"""

        main = f"""    <main>
      <section class="hero">
        <img class="icon" src="/LocalTranslate/icon.png" alt="{html.escape(c["brand"])} App Icon" width="112" height="112">
        <h1>{c["h1"]}</h1>
        <p class="tagline">{c["tagline"]}</p>
        <div class="hero-actions">
          <a class="button" href="{mac_url}" target="_blank" rel="noopener">{c["mac_btn"]}</a>
          <a class="button secondary" href="{chr_url}" target="_blank" rel="noopener">{c["chrome_btn"]}</a>
        </div>
      </section>

      <p class="lead">{c["lead"]}</p>
      {hero_shot}

      <h2>{c["features_h2"]}</h2>
      <section class="features">
{features_html}
      </section>

      <section aria-labelledby="tools-heading">
        <div class="section-head">
          <h2 id="tools-heading">{html.escape(s["tools_heading"])}</h2>
          <p>{html.escape(s["tools_sub"])}</p>
        </div>
        <div class="tool-cards">
{tool_cards}
        </div>
      </section>

      <h2>{c["shots_h2"]}</h2>
      <section class="shots">
{other_shots}
      </section>
{guides_section}
      <div class="links">
        <a href="{lt_path(code, "support")}">{c["links"][0]}</a>
        <a href="{lt_path(code, "privacy")}">{c["links"][1]}</a>
        <a href="{EULA}" target="_blank" rel="noopener">{c["links"][2]}</a>
      </div>
    </main>"""

        ld_app = {
            "@context": "https://schema.org",
            "@type": "SoftwareApplication",
            "name": "LocalTranslate: Offline MLX Translation for Mac",
            "alternateName": c["brand"],
            "operatingSystem": "macOS 14+ (Apple Silicon), Chrome, Safari",
            "applicationCategory": "UtilitiesApplication",
            "inLanguage": code,
            "url": ORIGIN + lt_path(code, ""),
            "downloadUrl": mac_url,
            "image": f"{ORIGIN}/LocalTranslate/img/{code}/1_overview.webp",
            "description": s["home_desc"],
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "publisher": {"@type": "Organization", "name": "NiceRhythm", "url": ORIGIN + "/"},
        }
        return self.shell(code, "", s["home_title"], s["home_desc"], main, [ld_app])

    def render_lt_doc(self, code: str, kind: str) -> str:
        c = CONTENT[code]
        body = c["support_body"] if kind == "support" else c["privacy_body"]
        # Rewrite relative links inside support/privacy to current locale paths
        body = body.replace('href="/LocalTranslate/privacy/"', f'href="{lt_path(code, "privacy")}"')
        body = body.replace('href="/LocalTranslate/support/"', f'href="{lt_path(code, "support")}"')
        body = body.replace('href="/LocalTranslate/"', f'href="{lt_prefix(code)}"')

        page_title = c["support_title"] if kind == "support" else c["privacy_title"]
        h1_txt = strip_tags(re.search(r"<h1>(.*?)</h1>", body, re.S).group(1))
        desc = f"{h1_txt} — {c['brand']} ({self.seo[code]['home_desc'][:120]})"

        main = f"""    <main>
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <a href="/">{html.escape(c["home_label"])}</a> › <a href="{lt_prefix(code)}">{html.escape(c["brand"])}</a> › <span>{html.escape(h1_txt)}</span>
      </nav>
      <article class="card">
{body}
      </article>
    </main>"""

        lds = [{
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "NiceRhythm", "item": ORIGIN + "/"},
                {"@type": "ListItem", "position": 2, "name": c["brand"], "item": ORIGIN + lt_prefix(code)},
                {"@type": "ListItem", "position": 3, "name": h1_txt, "item": ORIGIN + lt_path(code, kind)},
            ],
        }]
        if kind == "support":
            faqs = extract_faqs(body)
            if faqs:
                lds.append({
                    "@context": "https://schema.org",
                    "@type": "FAQPage",
                    "mainEntity": [
                        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                        for q, a in faqs
                    ],
                })
        return self.shell(code, kind, page_title, desc, main, lds, narrow=True)

    def render_lt_tool(self, code: str, slug: str) -> str:
        c = CONTENT[code]
        s = self.seo[code]
        td = s["tools"][slug]
        ui = s["ui"]
        subpath = f"tools/{slug}"
        mac_url = mac_store_url(code, td["ct"])
        chr_url = chrome_store_url(code, td["ct"])

        if slug == "mac-mlx-calculator":
            widget = f"""      <section id="lt-mlx-calc" class="lt-calc-grid">
        <div class="lt-panel">
          <div class="pb-field">
            <label for="lt-chip">{html.escape(ui["chipLabel"])}</label>
            <select id="lt-chip">
              <option value="m1">Apple M1 (Base)</option>
              <option value="m1-pro">Apple M1 Pro</option>
              <option value="m1-max">Apple M1 Max / Ultra</option>
              <option value="m2">Apple M2 (Base)</option>
              <option value="m2-pro">Apple M2 Pro</option>
              <option value="m2-max">Apple M2 Max / Ultra</option>
              <option value="m3">Apple M3 (Base)</option>
              <option value="m3-pro">Apple M3 Pro</option>
              <option value="m3-max">Apple M3 Max</option>
              <option value="m4" selected>Apple M4 (Base)</option>
              <option value="m4-pro">Apple M4 Pro</option>
              <option value="m4-max">Apple M4 Max</option>
            </select>
          </div>
          <div class="pb-field">
            <label for="lt-ram">{html.escape(ui["ramLabel"])}</label>
            <select id="lt-ram">
              <option value="8">8 GB</option>
              <option value="16" selected>16 GB</option>
              <option value="24">24 GB</option>
              <option value="32">32 GB</option>
              <option value="64">64 GB+</option>
            </select>
          </div>
          <div class="pb-field">
            <label for="lt-goal">{html.escape(ui["goalLabel"])}</label>
            <select id="lt-goal">
              <option value="fast">{html.escape(ui["goalFast"])}</option>
              <option value="balanced" selected>{html.escape(ui["goalBalanced"])}</option>
              <option value="quality">{html.escape(ui["goalQuality"])}</option>
            </select>
          </div>
        </div>

        <div class="lt-panel">
          <div>
            <span class="lt-stat-label">{html.escape(ui["recModel"])}</span>
            <div id="lt-out-model" class="lt-result-model">TranslateGemma 4B · 4-bit (MLX)</div>
          </div>
          <p id="lt-out-note" class="lt-result-note"></p>
          <div class="lt-stats">
            <div class="lt-stat"><span class="lt-stat-label">{html.escape(ui["estRam"])}</span><span id="lt-out-ram" class="lt-stat-val">—</span></div>
            <div class="lt-stat"><span class="lt-stat-label">{html.escape(ui["estSpeed"])}</span><span id="lt-out-speed" class="lt-stat-val">—</span></div>
            <div class="lt-stat"><span class="lt-stat-label">{html.escape(ui["estTtft"])}</span><span id="lt-out-ttft" class="lt-stat-val">—</span></div>
            <div class="lt-stat"><span class="lt-stat-label">{html.escape(ui["ramHeadroom"])}</span><span id="lt-out-headroom" class="lt-stat-val">—</span></div>
          </div>
          <div class="lt-bar-track"><div id="lt-ram-bar" class="lt-bar-fill" style="width:45%"></div></div>
        </div>
      </section>"""
        else:
            widget = f"""      <section id="lt-cost-calc" class="lt-calc-grid">
        <div class="lt-panel">
          <div class="pb-field">
            <label for="lt-pages"><span>{html.escape(ui["pagesPerDay"])}</span><strong id="lt-pages-val">20</strong></label>
            <input id="lt-pages" type="range" min="5" max="200" step="5" value="20">
          </div>
          <div class="pb-field">
            <label for="lt-words"><span>{html.escape(ui["wordsPerPage"])}</span><strong id="lt-words-val">900</strong></label>
            <input id="lt-words" type="range" min="300" max="3000" step="100" value="900">
          </div>
          <div class="pb-field">
            <label for="lt-provider">{html.escape(ui["providerLabel"])}</label>
            <select id="lt-provider">
              <option value="deepl" selected>DeepL API Pro (~$25 / 1M chars)</option>
              <option value="gpt4o">OpenAI GPT-4o / Claude Sonnet</option>
              <option value="gpt4omini">GPT-4o-mini / Budget Cloud LLM</option>
            </select>
          </div>
        </div>

        <div class="lt-panel">
          <div>
            <span class="lt-stat-label">{html.escape(ui["annualSave"])}</span>
            <div id="lt-out-save" class="lt-result-model">—</div>
          </div>
          <div class="lt-stats">
            <div class="lt-stat"><span class="lt-stat-label">{html.escape(ui["dailyTokens"])}</span><span id="lt-out-tokens" class="lt-stat-val">—</span></div>
            <div class="lt-stat"><span class="lt-stat-label">{html.escape(ui["annualCloud"])}</span><span id="lt-out-cloud" class="lt-stat-val">—</span></div>
          </div>
          <div class="lt-stat">
            <span class="lt-stat-label">{html.escape(ui["freeCover"])}</span>
            <span id="lt-out-free" class="lt-stat-val">—</span>
          </div>
        </div>
      </section>"""

        faqs_html = "\n".join(
            f'        <h3>{html.escape(q)}</h3>\n        <p>{html.escape(a)}</p>'
            for q, a in td.get("faqs", [])
        )
        other_slug = [x for x in TOOL_SLUGS if x != slug][0]
        guides_href = lt_path(code, "guides") if code in GUIDE_LANGS else "/LocalTranslate/guides/"
        guides_lbl = GUIDE_HUB[code]["nav"] if code in GUIDE_LANGS else GUIDE_HUB["en"]["nav"]

        main = f"""    <main>
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <a href="{lt_prefix(code)}">{html.escape(c["brand"])}</a> › <span>{html.escape(td["nav"])}</span>
      </nav>

      <section class="tool-hero">
        <span class="privacy-pill">{html.escape(ui["badge"])}</span>
        <h1>{html.escape(td["h1"])}</h1>
        <p>{html.escape(td["lead"])}</p>
      </section>

{widget}

      <section class="pb-upsell">
        <div>
          <h3>{html.escape(ui["upsellTitle"])}</h3>
          <p>{html.escape(ui["upsellBody"])}</p>
        </div>
        <div class="hero-actions">
          <a class="button" href="{mac_url}" target="_blank" rel="noopener">{c["mac_btn"]}</a>
          <a class="button secondary" href="{chr_url}" target="_blank" rel="noopener">{c["chrome_btn"]}</a>
        </div>
      </section>

      <article class="card">
        <h2>{html.escape(ui["faqHeading"])}</h2>
{faqs_html}
      </article>

      <div class="links">
        <a href="{lt_path(code, "tools/" + other_slug)}">{html.escape(s["tools"][other_slug]["nav"])}</a> ·
        <a href="{guides_href}">{html.escape(guides_lbl)}</a> ·
        <a href="{lt_prefix(code)}">{html.escape(c["brand"])}</a>
      </div>
    </main>"""

        lds = [
            {
                "@context": "https://schema.org",
                "@type": "WebApplication",
                "name": td["h1"],
                "url": ORIGIN + lt_path(code, subpath),
                "applicationCategory": "UtilitiesApplication",
                "operatingSystem": "Any (Web Browser)",
                "inLanguage": code,
                "description": td["desc"],
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            },
            {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": c["brand"], "item": ORIGIN + lt_prefix(code)},
                    {"@type": "ListItem", "position": 2, "name": td["nav"], "item": ORIGIN + lt_path(code, subpath)},
                ],
            },
        ]
        if td.get("faqs"):
            lds.append({
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in td["faqs"]
                ],
            })
        return self.shell(
            code, subpath, td["title"], td["desc"], main, lds,
            extra_scripts='\n  <script defer src="/LocalTranslate/tools.js"></script>',
        )

    def render_lt_guides_hub(self, code: str) -> str:
        c = CONTENT[code]
        s = self.seo[code]
        gh = GUIDE_HUB[code]
        mac_url = mac_store_url(code, "g_hub")
        chr_url = chrome_store_url(code, "g_hub")

        cards = "\n".join(
            f'        <a class="guide-card lt-guide-card" href="{lt_path(code, "guides/" + g["slug"])}">'
            f'<img src="/LocalTranslate/img/{code}/{g["hero_img"]}" alt="{html.escape(g["locales"][code]["h1"])}" loading="lazy">'
            f'<div class="guide-card-body">'
            f'<h2>{html.escape(g["locales"][code]["h1"])}</h2>'
            f'<p>{html.escape(g["locales"][code]["summary"])}</p>'
            f'<span class="guide-more">{html.escape(gh["read_more"])}</span>'
            f'</div></a>'
            for g in GUIDES
        )

        main = f"""    <main>
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <a href="{lt_prefix(code)}">{html.escape(c["brand"])}</a> › <span>{html.escape(gh["nav"])}</span>
      </nav>

      <section class="tool-hero">
        <h1>{html.escape(gh["h1"])}</h1>
        <p>{html.escape(gh["desc"])}</p>
      </section>

      <section class="guide-grid">
{cards}
      </section>

      <section class="pb-upsell">
        <div>
          <h3>{html.escape(s["ui"]["upsellTitle"])}</h3>
          <p>{html.escape(s["ui"]["upsellBody"])}</p>
        </div>
        <div class="hero-actions">
          <a class="button" href="{mac_url}" target="_blank" rel="noopener">{c["mac_btn"]}</a>
          <a class="button secondary" href="{chr_url}" target="_blank" rel="noopener">{c["chrome_btn"]}</a>
        </div>
      </section>
    </main>"""

        lds = [
            {
                "@context": "https://schema.org",
                "@type": "CollectionPage",
                "name": gh["h1"],
                "description": gh["desc"],
                "inLanguage": code,
                "url": ORIGIN + lt_path(code, "guides"),
                "hasPart": [
                    {"@type": "Article", "headline": g["locales"][code]["h1"], "url": ORIGIN + lt_path(code, "guides/" + g["slug"])}
                    for g in GUIDES
                ],
            },
            {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": c["brand"], "item": ORIGIN + lt_prefix(code)},
                    {"@type": "ListItem", "position": 2, "name": gh["nav"], "item": ORIGIN + lt_path(code, "guides")},
                ],
            },
        ]
        return self.shell(code, "guides", gh["title"], gh["desc"], main, lds, hreflang_langs=GUIDE_LANGS)

    def render_lt_guide(self, code: str, guide: dict) -> str:
        c = CONTENT[code]
        s = self.seo[code]
        gh = GUIDE_HUB[code]
        loc = guide["locales"][code]
        subpath = f"guides/{guide['slug']}"
        tool_url = lt_path(code, "tools/" + guide["tool"])
        mac_url = mac_store_url(code, guide["ct"])
        chr_url = chrome_store_url(code, guide["ct"])
        hero_src = f"/LocalTranslate/img/{code}/{guide['hero_img']}"
        body_html = loc["body"].replace("{tool_url}", tool_url).strip("\n")

        faqs_html = "\n".join(
            f'        <h3>{html.escape(q)}</h3>\n        <p>{html.escape(a)}</p>'
            for q, a in loc.get("faqs", [])
        )
        related = "\n".join(
            f'        <li><a href="{lt_path(code, "guides/" + other["slug"])}">{html.escape(other["locales"][code]["h1"])}</a></li>'
            for other in GUIDES if other["slug"] != guide["slug"]
        )

        main = f"""    <main>
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <a href="{lt_prefix(code)}">{html.escape(c["brand"])}</a> › <a href="{lt_path(code, "guides")}">{html.escape(gh["nav"])}</a> › <span>{html.escape(loc["h1"])}</span>
      </nav>

      <article class="card guide-article">
        <h1>{html.escape(loc["h1"])}</h1>
        <p class="meta">{TODAY} · {html.escape(c["brand"])}</p>
        <figure class="lt-guide-hero">
          <img src="{hero_src}" alt="{html.escape(loc["h1"])}">
        </figure>
{body_html}

        <div class="guide-cta-bar">
          <a class="button" href="{mac_url}" target="_blank" rel="noopener">{c["mac_btn"]}</a>
          <a class="button secondary" href="{chr_url}" target="_blank" rel="noopener">{c["chrome_btn"]}</a>
          <a class="button secondary" href="{tool_url}">{html.escape(gh["try_tool"])}</a>
        </div>

        <h2>{html.escape(s["ui"]["faqHeading"])}</h2>
{faqs_html}
      </article>

      <section class="card guide-related" aria-labelledby="related-heading">
        <h2 id="related-heading">{html.escape(gh["related"])}</h2>
        <ul>
{related}
        </ul>
      </section>
    </main>"""

        canonical = ORIGIN + lt_path(code, subpath)
        hero_abs = ORIGIN + hero_src
        lds = [
            {
                "@context": "https://schema.org",
                "@type": "Article",
                "headline": loc["h1"],
                "description": loc["desc"],
                "inLanguage": code,
                "datePublished": TODAY,
                "dateModified": TODAY,
                "image": hero_abs,
                "mainEntityOfPage": {"@type": "WebPage", "@id": canonical},
                "author": {"@type": "Organization", "name": "NiceRhythm", "url": ORIGIN + "/"},
                "publisher": {
                    "@type": "Organization",
                    "name": "NiceRhythm",
                    "url": ORIGIN + "/",
                    "logo": {"@type": "ImageObject", "url": f"{ORIGIN}/LocalTranslate/icon.png"},
                },
            },
            {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": c["brand"], "item": ORIGIN + lt_prefix(code)},
                    {"@type": "ListItem", "position": 2, "name": gh["nav"], "item": ORIGIN + lt_path(code, "guides")},
                    {"@type": "ListItem", "position": 3, "name": loc["h1"], "item": canonical},
                ],
            },
        ]
        if loc.get("faqs"):
            lds.append({
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in loc["faqs"]
                ],
            })
        return self.shell(
            code, subpath, loc["title"], loc["desc"], main, lds,
            narrow=True, hreflang_langs=GUIDE_LANGS, og_type="article", og_img=hero_abs,
        )

    def render_developer_hub(self) -> str:
        options = "".join(f'<option value="{c}">{html.escape(CONTENT[c]["label"])}</option>' for c in LANGS)
        brand = "".join(f'<span data-lang="{c}">{html.escape(CONTENT[c]["home_label"])}</span>' for c in LANGS)
        blocks = []
        for c in LANGS:
            pb_name, pb_desc, hub_tag = PB_CARD[c]
            lut_name, lut_desc = LUT_CAMERA_CARD[c]
            lt_name = CONTENT[c]["brand"]
            lt_desc = CONTENT[c]["tagline"]
            blocks.append(f"""    <div data-lang="{c}">
      <section class="hero">
        <p class="tagline">{html.escape(hub_tag)}</p>
      </section>
      <section class="apps">
        <a class="app-row" href="{pb_home_url(c)}">
          <img src="/assets/app-icon.png" alt="PhotoBorder">
          <div>
            <h3>{html.escape(pb_name)}</h3>
            <p>{html.escape(pb_desc)}</p>
          </div>
        </a>
        <a class="app-row" href="/LUTCamera/">
          <img src="/LUTCamera/app-icon.png" alt="LUT Camera">
          <div>
            <h3>{html.escape(lut_name)}</h3>
            <p>{html.escape(lut_desc)}</p>
          </div>
        </a>
        <a class="app-row" href="{lt_prefix(c)}">
          <img src="/LocalTranslate/icon.png" alt="LocalTranslate">
          <div>
            <h3>{html.escape(lt_name)}</h3>
            <p>{html.escape(lt_desc)}</p>
          </div>
        </a>
      </section>
    </div>""")

        ld_org = {
            "@context": "https://schema.org",
            "@type": "Organization",
            "name": "NiceRhythm",
            "url": ORIGIN + "/",
            "logo": f"{ORIGIN}/assets/app-icon.png",
            "sameAs": [PB_ORIGIN + "/"],
        }
        ld_list = {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": "Apps by NiceRhythm",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "PhotoBorder: White EXIF Frame", "url": PB_ORIGIN + "/"},
                {"@type": "ListItem", "position": 2, "name": "LUT Camera: Film & RAW", "url": ORIGIN + "/LUTCamera/"},
                {"@type": "ListItem", "position": 3, "name": "LocalTranslate: Offline MLX Translation for Mac", "url": ORIGIN + "/LocalTranslate/"},
            ],
        }
        gsc_tag = f'\n  <meta name="google-site-verification" content="{GSC_VERIFY}">' if GSC_VERIFY else ""
        return f"""<!doctype html>
<html lang="en" data-ui="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>NiceRhythm — Focused macOS &amp; iOS Apps (PhotoBorder, LUT Camera &amp; LocalTranslate)</title>
  <meta name="description" content="Indie macOS and iOS apps by NiceRhythm: PhotoBorder (EXIF white photo frames), LUT Camera (live .cube/.xmp 3D LUT &amp; RAW camera), and LocalTranslate (100% offline Apple Silicon MLX translation).">{gsc_tag}
  <link rel="canonical" href="{ORIGIN}/">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="NiceRhythm">
  <meta property="og:title" content="NiceRhythm — PhotoBorder, LUT Camera &amp; LocalTranslate">
  <meta property="og:description" content="Focused, privacy-first macOS &amp; iOS apps by NiceRhythm.">
  <meta property="og:url" content="{ORIGIN}/">
  <meta property="og:image" content="{ORIGIN}/LocalTranslate/img/en/1_overview.webp">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/assets/favicon.png">
  <link rel="apple-touch-icon" href="/assets/app-icon.png">
  <link rel="stylesheet" href="/assets/style.css">
  <script src="/assets/lang.js"></script>
  <script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "{CF_BEACON_TOKEN}"}}'></script>
{json_ld_tag(ld_org)}
{json_ld_tag(ld_list)}
</head>
<body>
  <div class="wrap">
    <header class="site">
      <a class="brand" href="/">{brand}</a>
      <select class="lang-select" aria-label="Language">{options}</select>
    </header>
{chr(10).join(blocks)}
    <footer class="site">
      <span>© 2026 NiceRhythm</span>
      <span><a href="{PB_ORIGIN}/">PhotoBorder</a> · <a href="/LUTCamera/">LUT Camera</a> · <a href="/LocalTranslate/">LocalTranslate</a></span>
    </footer>
  </div>
</body>
</html>
"""

    def write(self):
        # 1. Developer Hub
        (REPO / "index.html").write_text(self.render_developer_hub())
        self.sitemap_entries = [
            (f"{ORIGIN}/", "0.9", None),
            (f"{ORIGIN}/LUTCamera/", "0.9", None),
            (f"{ORIGIN}/LUTCamera/support/", "0.7", None),
            (f"{ORIGIN}/LUTCamera/privacy/", "0.4", None),
            (f"{ORIGIN}/LUTCamera/terms/", "0.4", None),
        ]

        # 2. LocalTranslate 18-language core + interactive tools
        core_subpaths = ["", "support", "privacy"] + [f"tools/{slug}" for slug in TOOL_SLUGS]
        for subpath in core_subpaths:
            group = {}
            for code in LANGS:
                rel = lt_path(code, subpath).lstrip("/")
                target = REPO / rel / "index.html"
                target.parent.mkdir(parents=True, exist_ok=True)
                if subpath == "":
                    content = self.render_lt_home(code)
                elif subpath in ("support", "privacy"):
                    content = self.render_lt_doc(code, subpath)
                else:
                    content = self.render_lt_tool(code, subpath.split("/", 1)[1])
                target.write_text(content)
                group[code] = ORIGIN + lt_path(code, subpath)

            prio = "1.0" if subpath == "" else ("0.9" if subpath.startswith("tools/") else ("0.7" if subpath == "support" else "0.4"))
            for code, loc in group.items():
                self.sitemap_entries.append((loc, prio, group))

        # 3. Phase 2: 6 blue-ocean guides + hub across 6 priority markets
        hub_group = {}
        for code in GUIDE_LANGS:
            rel = lt_path(code, "guides").lstrip("/")
            target = REPO / rel / "index.html"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(self.render_lt_guides_hub(code))
            hub_group[code] = ORIGIN + lt_path(code, "guides")
        for code, loc in hub_group.items():
            self.sitemap_entries.append((loc, "0.8", hub_group))

        for guide in GUIDES:
            subpath = f"guides/{guide['slug']}"
            g_group = {}
            for code in GUIDE_LANGS:
                rel = lt_path(code, subpath).lstrip("/")
                target = REPO / rel / "index.html"
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(self.render_lt_guide(code, guide))
                g_group[code] = ORIGIN + lt_path(code, subpath)
            for code, loc in g_group.items():
                self.sitemap_entries.append((loc, "0.85", g_group))

        # Friendly /LocalTranslate/en/ -> /LocalTranslate/ redirect
        en_redir = REPO / "LocalTranslate" / "en" / "index.html"
        en_redir.parent.mkdir(parents=True, exist_ok=True)
        en_redir.write_text(f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>LocalTranslate</title>
  <link rel="canonical" href="{ORIGIN}/LocalTranslate/">
  <meta name="robots" content="noindex,follow">
  <meta http-equiv="refresh" content="0;url={ORIGIN}/LocalTranslate/">
</head>
<body><p>Redirecting to <a href="{ORIGIN}/LocalTranslate/">{ORIGIN}/LocalTranslate/</a>…</p></body>
</html>
""")

        # 4. robots.txt & sitemap.xml
        (REPO / "robots.txt").write_text(
            "User-agent: *\n"
            "Allow: /\n"
            "Disallow: /site-src/\n\n"
            f"Sitemap: {ORIGIN}/sitemap.xml\n"
        )
        (REPO / "sitemap.xml").write_text(self.build_sitemap())
        print(f"Built nicerhythm.net: {len(self.sitemap_entries)} SEO URLs in sitemap.xml")

    def build_sitemap(self) -> str:
        entries = []
        for loc, prio, group in self.sitemap_entries:
            alts = ""
            if group:
                xdef = group["en"]
                lines = [f'    <xhtml:link rel="alternate" hreflang="{c}" href="{u}"/>' for c, u in group.items()]
                lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{xdef}"/>')
                alts = "\n" + "\n".join(lines)
            entries.append(
                f"  <url>\n"
                f"    <loc>{loc}</loc>\n"
                f"    <lastmod>{TODAY}</lastmod>\n"
                f"    <priority>{prio}</priority>{alts}\n"
                f"  </url>"
            )
        return (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
            '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(entries)
            + "\n</urlset>\n"
        )


if __name__ == "__main__":
    NiceRhythmSite().write()
