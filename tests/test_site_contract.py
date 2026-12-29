from pathlib import Path
import json
import re
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
LANDING = ROOT / "landing"
PAY = ROOT / "pay-site"


def test_required_files_exist():
    for path in (
        "index.html",
        "robots.txt",
        "sitemap.xml",
        "llms.txt",
        "assets/seo.css",
        "assets/seo.js",
        "assets/about.css",
        "img/kirill-popov.jpg",
        "lichnye-finansy/index.html",
        "o-proekte/index.html",
        "byudzhet-na-mesyats/index.html",
    ):
        assert (LANDING / path).is_file(), path


def test_main_build_marker_and_metrica():
    text = (LANDING / "index.html").read_text(encoding="utf-8")
    app = (LANDING / "assets/home/app.js").read_text(encoding="utf-8")
    assert 'meta name="build" content="' in text
    assert "112705935" in app and "44147844" not in text + app
    # Метрика включается только после согласия
    assert 'if (get() === "yes") metrika(); else if (!get()) box.hidden = false;' in app
    assert "mc.yandex.ru" not in text
    for pos in ("top", "hero", "final"):
        assert f'href="/go/appstore?from={pos}" data-pos="{pos}"' in text


def test_main_links_to_every_material_and_legal_page():
    text = (LANDING / "index.html").read_text(encoding="utf-8")
    assert 'id="materials"' in text and 'href="lichnye-finansy/"' in text
    materials = text.split('id="materials"', 1)[1].split("</section>", 1)[0]
    slugs = re.findall(r'<li><a href="([a-z0-9-]+)/">', materials)
    assert len(slugs) == len(set(slugs)) >= 18
    for slug in slugs:
        assert (LANDING / slug / "index.html").is_file(), slug
    footer = text.split("<footer>", 1)[1]
    for link in ("pay.kubysh.com/account/", "pay.kubysh.com/offer/", "pay.kubysh.com/recurrent/", '"/privacy/"', '"/terms/"', '"/o-proekte/"'):
        assert link in footer, link


def test_main_text_and_layout_do_not_wait_for_3d():
    text = (LANDING / "index.html").read_text(encoding="utf-8")
    app = (LANDING / "assets/home/app.js").read_text(encoding="utf-8")
    # Стили внутри страницы, сцена грузится после текста: без нее остаются картинка и весь текст
    assert 'rel="stylesheet"' not in text
    assert "three.module" not in text and "scene.js" not in text
    assert 'addEventListener("load", wake, { once: true })' in app
    assert "/assets/home/img/poster.webp" in text and "<h1>" in text
    # Скрипты с ?v= браузер хранит год: меняете любой, поднимайте версию у всех сразу
    scene = (LANDING / "assets/home/scene.js").read_text(encoding="utf-8")
    versions = re.findall(r"/(?:app|scene|mascot|clouds|three\.module\.min)\.js\?v=(\w+)", text + app + scene)
    assert len(versions) == 5 and len(set(versions)) == 1, versions
    for path in set(re.findall(r"/assets/home/[\w./-]+", text)):
        assert (LANDING / path.lstrip("/")).is_file(), path


def test_main_faq_markup_matches_visible_answers():
    import html

    text = (LANDING / "index.html").read_text(encoding="utf-8")
    clean = lambda t: html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\u00a0", " ").strip()
    visible = [(clean(q), clean(a)) for q, a in re.findall(r"<summary>(.*?)</summary><p>(.*?)</p></details>", text, re.S)]
    graph = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', text, re.S)[1])["@graph"]
    faq = next(node for node in graph if node["@type"] == "FAQPage")["mainEntity"]
    assert visible == [(q["name"], q["acceptedAnswer"]["text"]) for q in faq] and len(faq) >= 12


def test_main_has_complete_search_and_social_metadata():
    text = (LANDING / "index.html").read_text(encoding="utf-8")
    for expected in (
        '<link rel="canonical" href="https://kubysh.com/">',
        '<meta property="og:url" content="https://kubysh.com/">',
        '<meta property="og:image" content="https://kubysh.com/og-cover.jpg">',
        '<meta name="twitter:card" content="summary_large_image">',
        '"@type": "SoftwareApplication"',
        '"applicationCategory": "FinanceApplication"',
        '"downloadUrl": "https://apps.apple.com/app/id6778792103"',
    ):
        assert expected in text
    assert text.count('<meta name="robots"') == 1
    assert text.count('<meta property="og:url"') == 1


def test_main_landing_local_assets_exist():
    text = (LANDING / "index.html").read_text(encoding="utf-8")
    references = set(re.findall(r'(?:src|href)=["\']([^"\']+)["\']', text))
    references.update(re.findall(r'url\((?:["\'])?([^\)"\']+)', text))
    asset_suffixes = (".css", ".ico", ".jpeg", ".jpg", ".js", ".png", ".webp", ".woff", ".woff2")

    for reference in references:
        clean = reference.split("#", 1)[0].split("?", 1)[0].strip()
        if clean.startswith(("data:", "http://", "https://", "mailto:", "tel:", "javascript:")):
            continue
        if not clean.lower().endswith(asset_suffixes):
            continue
        assert (LANDING / clean.lstrip("/")).is_file(), reference


def test_all_landing_pages_reference_existing_local_assets():
    asset_suffixes = (".css", ".ico", ".jpeg", ".jpg", ".js", ".png", ".webp", ".woff", ".woff2")
    for page in LANDING.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        references = set(re.findall(r'(?:src|href)=["\']([^"\']+)["\']', text))
        references.update(re.findall(r'url\((?:["\'])?([^\)"\']+)', text))
        for reference in references:
            clean = reference.split("#", 1)[0].split("?", 1)[0].strip()
            if clean.startswith(("data:", "http://", "https://", "mailto:", "tel:", "javascript:")):
                continue
            if not clean.lower().endswith(asset_suffixes):
                continue
            asset = LANDING / clean.lstrip("/") if clean.startswith("/") else page.parent / clean
            assert asset.resolve().is_file(), f"{page}: {reference}"


def test_seo_cluster_has_unique_canonicals_and_sitemap_entries():
    sitemap = (LANDING / "sitemap.xml").read_text(encoding="utf-8")
    required = (
        "/tablica-dohodov-i-rashodov/",
        "/kak-raspredelit-zarplatu/",
        "/kak-kopit-dengi/",
        "/kak-nakopit-na-kvartiru/",
        "/kak-nakopit-na-mashinu/",
        "/prilozhenie-dlya-kontrolya-rashodov/",
        "/finansovyy-stress/",
        "/byudzhet-na-mesyats/",
    )
    for path in required:
        assert f"https://kubysh.com{path}" in sitemap

    canonicals = []
    for page in LANDING.glob("*/index.html"):
        text = page.read_text(encoding="utf-8")
        match = re.search(r'<link rel="canonical" href="([^"]+)"', text)
        if match:
            canonicals.append(match.group(1))
    assert canonicals
    assert len(canonicals) == len(set(canonicals))


def test_sitemap_uses_truthful_lastmod_without_ignored_hints():
    sitemap = (LANDING / "sitemap.xml").read_text(encoding="utf-8")
    assert "<changefreq>" not in sitemap
    assert "<priority>" not in sitemap
    root = ElementTree.fromstring(sitemap)
    namespace = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    rows = root.findall("s:url", namespace)
    assert rows
    for row in rows:
        assert row.find("s:loc", namespace) is not None
        assert row.find("s:lastmod", namespace) is not None


def test_generated_pages_expose_article_entities_and_social_images():
    for page in LANDING.glob("*/index.html"):
        text = page.read_text(encoding="utf-8")
        if '/assets/seo.css?' not in text:
            continue
        assert '<meta property="og:image" content="https://kubysh.com/og-cover.jpg">' in text
        assert '<script type="application/ld+json">' in text


def test_all_json_ld_is_valid_json():
    for page in LANDING.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        blocks = re.findall(
            r'<script type="application/ld\+json">(.*?)</script>',
            text,
            flags=re.DOTALL,
        )
        for block in blocks:
            json.loads(block)


def test_about_page_connects_creator_product_and_publications():
    text = (LANDING / "o-proekte/index.html").read_text(encoding="utf-8")
    for expected in (
        '<link rel="canonical" href="https://kubysh.com/o-proekte/">',
        '"@type": "Person"',
        '"name": "Кирилл Попов"',
        '"founder": {"@id": "https://kubysh.com/o-proekte/#kirill-popov"}',
        'https://habr.com/ru/users/popov_kirill_a/',
        'https://vc.ru/id6066630',
        'id6778792103?ppid=',
        '/img/kirill-popov.jpg',
    ):
        assert expected in text

    sitemap = (LANDING / "sitemap.xml").read_text(encoding="utf-8")
    assert "https://kubysh.com/o-proekte/" in sitemap


def test_ai_search_discovery_files_are_consistent():
    robots = (LANDING / "robots.txt").read_text(encoding="utf-8")
    assert "User-agent: OAI-SearchBot\nAllow: /" in robots
    llms = (LANDING / "llms.txt").read_text(encoding="utf-8")
    assert "Кубыш — приложение для iPhone, которое помогает копить, избавляться от долгов" in llms
    assert "https://apps.apple.com/app/id6778792103" in llms
    key = "e71cfcc509bb37c30ca5eafc01a4bb9a"
    assert (LANDING / f"{key}.txt").read_text(encoding="utf-8").strip() == key


def test_product_definition_is_the_same_everywhere():
    # Алиса склеивает сущность по одинаковому определению на главной, в разметке и llms.txt
    definition = "Кубыш — приложение для iPhone, которое помогает копить, избавляться от долгов, планировать бюджет и спокойно жить до зарплаты."
    main = (LANDING / "index.html").read_text(encoding="utf-8")
    assert main.count(definition) >= 3  # SoftwareApplication, FAQ в разметке и видимый FAQ
    assert "сколько можно тратить" not in main.split("</title>", 1)[0]
    llms = (LANDING / "llms.txt").read_text(encoding="utf-8")
    assert llms.split("\n> ", 1)[1].startswith(definition)
    sitemap = (LANDING / "sitemap.xml").read_text(encoding="utf-8")
    assert "https://kubysh.com/kak-nakopit-bez-stressa/" in sitemap
    assert 'href="kak-nakopit-bez-stressa/"' in main


def test_generated_seo_pages_track_appstore_clicks():
    js = (LANDING / "assets/seo.js").read_text(encoding="utf-8")
    assert "kubysh_cookie_consent_v2" in js
    assert "if(consent()==='yes')startMetrika()" in js
    assert "showConsent()" in js
    assert "goal('appstore_click',params)" in js
    assert "seo_appstore_click" in js
    assert "112705935" in js
    assert "44147844" not in js
    assert js.count("goal('seo_appstore_click',params)") == 1


def test_seo_analytics_does_not_load_before_consent():
    js = (LANDING / "assets/seo.js").read_text(encoding="utf-8")
    assert "if(value==='yes')startMetrika();" in js
    assert "if(consent()==='yes')startMetrika();" in js
    assert js.count("startMetrika();") == 2
    start_function = js.split("function startMetrika(){", 1)[1].split(
        "function goal", 1
    )[0]
    assert "https://mc.yandex.ru/metrika/tag.js" in start_function


def test_nginx_routes_hosts_explicitly():
    text = (ROOT / "nginx/default.conf").read_text(encoding="utf-8")
    for expected in (
        "listen 80 default_server;",
        "location = /healthz",
        "server_name www.kubysh.com;",
        "return 301 https://kubysh.com$request_uri;",
        "server_name kubysh.com;",
        "root /srv/www/kubysh;",
        'default "no-cache, must-revalidate";',
        "add_header Cache-Control $kubysh_cache always;",
        "gzip_types text/css",
        "server_name pay.kubysh.com;",
        "root /srv/www/pay;",
        'Cache-Control "no-store, must-revalidate"',
        "Content-Security-Policy",
    ):
        assert expected in text
    assert "'unsafe-inline'; img-src" in text  # only style-src may be inline
    assert "script-src 'self' https://appleid.cdn-apple.com;" in text


def test_pay_site_required_pages_exist():
    for path in (
        "index.html",
        "account/index.html",
        "offer/index.html",
        "recurrent/index.html",
        "privacy/index.html",
        "pay/success/index.html",
        "pay/fail/index.html",
        "robots.txt",
        "assets/pay-config.js",
    ):
        assert (PAY / path).is_file(), path


def test_pay_account_has_app_return_and_no_public_requisites():
    text = (PAY / "account/index.html").read_text(encoding="utf-8")
    assert 'href="kubyshka://"' in text
    active = text.split('<section id="state-active"', 1)[1].split("</section>", 1)[0]
    assert "Условия:" not in active


def test_success_page_can_return_to_app():
    text = (PAY / "pay/success/index.html").read_text(encoding="utf-8")
    assert 'href="kubyshka://"' in text
    assert "https://apps.apple.com/app/id6778792103" in text


def test_transactional_pages_do_not_publish_business_requisites():
    for page in (
        PAY / "index.html",
        PAY / "account/index.html",
        PAY / "pay/success/index.html",
        PAY / "pay/fail/index.html",
    ):
        text = page.read_text(encoding="utf-8")
        for marker in ("ОГРНИП", "ИНН ", "ИП Попов"):
            assert marker not in text, f"{marker!r} leaked into {page}"


def test_account_loads_apple_sdk_before_click_handler():
    html = (PAY / "account/index.html").read_text(encoding="utf-8")
    assert "appleid.auth.js" in html
    assert "/assets/pay-auth.js" in html
    assert html.index("appleid.auth.js") < html.index("/assets/pay-auth.js")
    # CHECKOUT-STEPS-1: синхронный скрипт Apple держал весь кабинет на спиннере, билет не принимался.
    assert '<script async src="https://appleid.cdn-apple.com' in html

    auth_js = (PAY / "assets/pay-auth.js").read_text(encoding="utf-8")
    assert "sdkReady()" in auth_js
    assert "sdkReady()\n      ? beginAppleSignIn" in auth_js


def test_pay_site_scripts_are_never_inline():
    for page in PAY.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        for tag in re.findall(r"<script\b[^>]*>", text):
            assert "src=" in tag, f"inline script in {page}"


def test_merged_seo_pages_redirect_to_strong_pages():
    conf = (ROOT / "nginx" / "default.conf").read_text(encoding="utf-8")
    sitemap = (LANDING / "sitemap.xml").read_text(encoding="utf-8")
    for old, new in (("uchet-rashodov-i-dohodov", "tablica-dohodov-i-rashodov"), ("planirovanie-byudzheta", "byudzhet-na-mesyats"), ("planirovshchik-byudzheta", "byudzhet-na-mesyats"), ("kontrol-finansov", "byudzhet-na-mesyats"), ("finansovye-celi", "kak-kopit-dengi"), ("kak-nakopit-na-svadbu", "kak-kopit-dengi"), ("kalkulyator-finansovoy-podushki", "finansovaya-podushka"), ("kalkulyator-nakopleniy", "prilozhenie-kopilka"), ("analiz-rashodov", "kuda-uhodyat-dengi"), ("kak-ekonomit-dengi", "kuda-uhodyat-dengi"),):
        assert f"^/{old}/?$ {{ return 301 https://kubysh.com/{new}/; }}" in conf
        assert f"/{old}/" not in sitemap
        assert not (LANDING / old).exists()


def test_budget_template_is_downloadable():
    assert (LANDING / "files" / "tablica-dohodov-i-rashodov-kubysh.xlsx").stat().st_size > 5000
    page = (LANDING / "tablica-dohodov-i-rashodov" / "index.html").read_text(encoding="utf-8")
    assert 'href="/files/tablica-dohodov-i-rashodov-kubysh.xlsx"' in page and "js-download" in page


def test_main_rating_markup_matches_visible_rating():
    # Рейтинг синхронизирует scripts/sync_app_rating.py из iTunes lookup, руками не вписывать
    text = (LANDING / "index.html").read_text(encoding="utf-8")
    rating = re.search(r'"ratingValue": "(\d\.\d)",\n    "ratingCount": "(\d+)"', text)
    if "aggregateRating" not in text:
        return
    assert rating, "aggregateRating без ratingValue/ratingCount"
    visible = re.findall(r"★ (\d,\d) в App Store", text)
    assert visible and set(visible) == {rating.group(1).replace(".", ",")}


def test_checkout_placement_flags_reach_signin_and_plans():
    # PAY-PLACEMENT-FLAGS-1: флаги из приложения — только счётчики и итог недели, строгий формат.
    handoff = (PAY / "assets/pay-handoff.js").read_text(encoding="utf-8")
    for flag in ("days:", "tx:", "week:"):
        assert flag in handoff
    account = (PAY / "assets/account.js").read_text(encoding="utf-8")
    for placement in ("support:", "bank_tile:", "bank_list:", "weekly_digest:"):
        assert placement in account
    assert "resolveContext().variant" in account
    html = (PAY / "account/index.html").read_text(encoding="utf-8")
    assert 'id="signin-title"' in html and 'id="signin-lead"' in html


def test_tribute_alt_payment_is_server_switched():
    # PAY-TRIBUTE-1: кнопка оплаты картой другой страны скрыта, пока сервер не отдал alt_providers.
    html = (PAY / "account/index.html").read_text(encoding="utf-8")
    assert 'id="alt-pay" hidden' in html and 'id="alt-pay-btn"' in html
    account = (PAY / "assets/account.js").read_text(encoding="utf-8")
    assert "alt_providers" in account and "startTributePayment" in account
    api = (PAY / "assets/pay-api.js").read_text(encoding="utf-8")
    assert "/web/payments/tribute/start" in api


JANUARY_2027 = (
    "zarplata-v-yanvare-2027",
    "skolko-otkladyvat-s-zarplaty",
    "kak-nakopit-million",
    "kak-nakopit-na-otpusk",
    "kak-nakopit-100000-rubley",
    "tablica-nakopleniy",
    "treker-nakopleniy",
    "finansovyy-plan-na-2027-god",
)


def test_january_2027_pages_are_linked_and_have_sane_meta():
    sitemap = (LANDING / "sitemap.xml").read_text(encoding="utf-8")
    llms = (LANDING / "llms.txt").read_text(encoding="utf-8")
    linked = "".join(
        (LANDING / p / "index.html").read_text(encoding="utf-8")
        for p in ("lichnye-finansy", "kalkulyatory")
    )
    for slug in JANUARY_2027:
        page = (LANDING / slug / "index.html").read_text(encoding="utf-8")
        title = re.search(r"<title>(.*?)</title>", page).group(1)
        desc = re.search(r'<meta name="description" content="(.*?)"', page).group(1)
        assert len(title) <= 65, (slug, len(title))
        assert 90 <= len(desc) <= 170, (slug, len(desc))
        assert "—" not in page.split("<main", 1)[1].split("</main>", 1)[0], slug
        assert f"https://kubysh.com/{slug}/" in sitemap, slug
        assert f"/{slug}/" in llms, slug
        assert f'href="/{slug}/"' in linked, slug


def test_app_store_banner_is_on_every_seo_page():
    for page in LANDING.glob("*/index.html"):
        text = page.read_text(encoding="utf-8")
        if page.parent.name not in ("privacy", "terms", "o-proekte"):
            assert text.count('name="apple-itunes-app"') == 1, page
            assert 'href="https://apps.apple.com/app/id6778792103"' not in text, page


def test_every_linked_download_exists():
    for page in LANDING.glob("*/index.html"):
        for name in re.findall(r'href="/files/([^"]+)"', page.read_text(encoding="utf-8")):
            assert (LANDING / "files" / name).stat().st_size > 5000, (page, name)


def test_excel_templates_keep_calculated_values():
    # Просмотр на iPhone и в мессенджерах показывает сохраненное значение, а не считает формулу
    import zipfile

    for path in (LANDING / "files").glob("*.xlsx"):
        with zipfile.ZipFile(path) as book:
            for name in book.namelist():
                if name.startswith("xl/worksheets/sheet"):
                    xml = book.read(name).decode("utf-8")
                    assert not re.search(r"</f>(?:<v ?/>|<v></v>|</c>)", xml), (path.name, name)


def test_auto_record_pages_match_the_app():
    guide = (LANDING / "uchet-rashodov-iz-sms-i-pushey/index.html").read_text(encoding="utf-8")
    choice = (LANDING / "avtomaticheskiy-uchet-rashodov/index.html").read_text(encoding="utf-8")
    home = (LANDING / "index.html").read_text(encoding="utf-8")
    for page in (guide, choice):
        assert "—" not in page.split("<main", 1)[1].split("</main>", 1)[0].split("Подготовлено редакцией", 1)[0]
        assert "iOS 27" in page and "Альфа-Банк" in page and "Озон Банк" in page
    assert 'href="/uchet-rashodov-iz-sms-i-pushey/"' in choice and 'href="/uchet-rashodov-iz-sms-i-pushey/"' in home
    # Траты записываются из СМС, поэтому обещать «доступ к СМС не нужен» и «все хранится на телефоне» нельзя
    for page in LANDING.glob("**/index.html"):
        text = page.read_text(encoding="utf-8")
        assert "СМС не нужен" not in text and "не видит СМС" not in text, page
        assert "План и записи хранятся на телефоне, банк" not in text, page
        assert not re.search(r"<strong>[A-Z][a-z]+ [a-z ]+</strong><span>Продолжить", text), page


NEW_20261229 = ("metod-konvertov", "alternativa-coinkeeper", "alternativa-dzen-mani", "kak-nakopit-na-remont")
STRENGTHENED = ("kak-nakopit-bez-stressa", "kak-nakopit-na-telefon", "prilozhenie-kopilka", "tablica-dohodov-i-rashodov", "pravilo-50-30-20")


def test_december_29_pages_are_linked_and_have_sane_meta():
    sitemap = (LANDING / "sitemap.xml").read_text(encoding="utf-8")
    hub = (LANDING / "lichnye-finansy/index.html").read_text(encoding="utf-8")
    for slug in NEW_20261229 + STRENGTHENED:
        page = (LANDING / slug / "index.html").read_text(encoding="utf-8")
        title = re.search(r"<title>(.*?)</title>", page).group(1)
        desc = re.search(r'<meta name="description" content="(.*?)"', page).group(1)
        assert len(title) <= 65, (slug, len(title))
        assert 90 <= len(desc) <= 190, (slug, len(desc))
        assert f"https://kubysh.com/{slug}/</loc><lastmod>2026-12-29" in sitemap, slug
        assert f'href="/{slug}/"' in hub, slug
        if slug in NEW_20261229:
            assert "—" not in page.split("<main", 1)[1].split("</main>", 1)[0], slug


def test_direct_banks_are_named_the_same_everywhere():
    # 1.8.9: Озон и Альфа подключаются так же, как Сбер, Т-Банк и Яндекс Банк
    for page in [LANDING / "index.html", *LANDING.glob("*/index.html"), LANDING / "llms.txt"]:
        text = page.read_text(encoding="utf-8")
        assert "Нет, ввод вручную" not in text and "Подключение к банку не требуется" not in text, page
        for sentence in re.split(r"(?<=[.!?<>])", text):
            if "Сбер" in sentence and "Т-Банк" in sentence and "Яндекс Банк" in sentence:
                assert "Альфа-Банк" in sentence and "Озон Банк" in sentence, (page, sentence[:200])
