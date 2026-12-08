# -*- coding: utf-8 -*-
"""Magyar aloldalak és főoldal-cikk percentoria.com-hoz."""
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent

LOGO = """<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#fdcc52"></rect><circle cx="11" cy="11" r="3.1" fill="none" stroke="#222" stroke-width="2"></circle><circle cx="21" cy="21" r="3.1" fill="none" stroke="#222" stroke-width="2"></circle><path d="M22.2 8.2 L9.8 23.8" fill="none" stroke="#222" stroke-width="2" stroke-linecap="round"></path></svg>"""

NAV = [
    ("../", "Kalkulátor"),
    ("../pontszam-szazalek/", "Pontszám"),
    ("../szazalekos-valtozas/", "Változás"),
    ("../szazalekos-kulonbseg/", "Különbség"),
    ("../szazalek-keplet/", "Képlet"),
    ("../mi-a-szazalek/", "Százalék"),
]

OLD_DIRS = [
    "marks-percentage-calculator",
    "percentage-change-calculator",
    "percentage-difference-calculator",
    "percentage-formula",
    "what-is-a-percentage",
    "about",
    "about-cookies",
]

HU_URLS = [
    "https://percentoria.com/",
    "https://percentoria.com/pontszam-szazalek/",
    "https://percentoria.com/szazalekos-valtozas/",
    "https://percentoria.com/szazalekos-kulonbseg/",
    "https://percentoria.com/szazalek-keplet/",
    "https://percentoria.com/mi-a-szazalek/",
    "https://percentoria.com/rolunk/",
    "https://percentoria.com/sutik/",
]


def shell(slug, title, desc, info, hero, body, current):
    nav_items = []
    for href, label in NAV:
        cur = current.rstrip("/") + "/" if not current.endswith("/") else current
        attr = ' aria-current="page"' if href.rstrip("/") + "/" == cur or href == current else ""
        nav_items.append(f'<li><a href="{href}"{attr}>{label}</a></li>')
    return f"""<!DOCTYPE html>
<html lang="hu">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="https://percentoria.com/{slug}">
  <meta name="theme-color" content="#7b4397">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://percentoria.com/{slug}">
  <meta property="og:locale" content="hu_HU">
  <meta property="og:site_name" content="Percentoria">
  <link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="../css/styles.css">
  <script>document.documentElement.classList.add("js");</script>
</head>
<body>
  <a class="skip" href="#main">Ugrás a tartalomhoz</a>
  <div class="info-bar">{info}</div>
  <header class="site-nav">
    <div class="container nav-inner">
      <a class="logo" href="../">{LOGO}<span>Percentoria</span></a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-menu">Menü
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"></path></svg>
      </button>
      <ul id="site-menu" class="nav-menu">
        {''.join(nav_items)}
      </ul>
    </div>
  </header>
  <main id="main">
    {hero}
    {body}
  </main>
  <footer class="site-footer">
    <div class="container footer-grid">
      <div>
        <p class="footer-brand">Percentoria</p>
        <p>Ingyenes százalék kalkulátor. Írd be a két számot, nézd meg az eredményt és a képletet.</p>
      </div>
      <nav class="footer-col" aria-label="Kalkulátorok">
        <p class="footer-title">Kalkulátorok</p>
        <ul>
          <li><a href="../">Százalék kalkulátor</a></li>
          <li><a href="../pontszam-szazalek/">Pontszám</a></li>
          <li><a href="../szazalekos-valtozas/">Változás</a></li>
          <li><a href="../szazalekos-kulonbseg/">Különbség</a></li>
        </ul>
      </nav>
      <nav class="footer-col" aria-label="Útmutató">
        <p class="footer-title">Útmutató</p>
        <ul>
          <li><a href="../szazalek-keplet/">Százalék képlet</a></li>
          <li><a href="../mi-a-szazalek/">Mi a százalék?</a></li>
          <li><a href="../rolunk/">Rólunk</a></li>
          <li><a href="../sutik/">Sütik</a></li>
        </ul>
      </nav>
      <nav class="footer-col" aria-label="Források">
        <p class="footer-title">Források</p>
        <ul>
          <li><a href="https://www.ksh.hu/">KSH</a></li>
          <li><a href="https://nav.gov.hu/">NAV – áfa</a></li>
        </ul>
      </nav>
    </div>
    <div class="container">
      <p class="legal">© 2026 Percentoria · percentoria.com</p>
    </div>
  </footer>
  <script type="module" src="../js/main.js"></script>
</body>
</html>
"""


def hero_block(h1, lede, form="", short=True):
    cls = "hero hero-short" if short else "hero"
    return f"""<section class="{cls}">
      <div class="container">
        <div class="hero-intro">
          <h1>{h1}</h1>
          <hr class="hero-rule">
          <p class="lede">{lede}</p>
        </div>
        {form}
      </div>
    </section>"""


def write_page(slug, html):
    d = ROOT / slug.strip("/")
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(html, encoding="utf-8")
    print("wrote", d / "index.html")


MARKS_FORM = """
        <form class="calc" data-kind="marks" id="calc-marks">
          <fieldset>
            <legend>Pontszám százalékba</legend>
            <label class="field">
              <span class="field-label" id="marks-a-label">Elért pont</span>
              <input id="marks-a" name="a" type="text" inputmode="decimal" autocomplete="off" spellcheck="false" value="42" aria-labelledby="marks-a-label">
            </label>
            <p class="sentence">a</p>
            <label class="field">
              <span class="field-label" id="marks-b-label">Összpont</span>
              <input id="marks-b" name="b" type="text" inputmode="decimal" autocomplete="off" spellcheck="false" value="50" aria-labelledby="marks-b-label">
            </label>
            <p class="calc-result"><span class="calc-result-label">Eredmény:</span> <span class="calc-value"></span></p>
            <p class="calc-status"></p>
            <p class="visually-hidden" data-live aria-live="polite"></p>
            <button type="submit">Számolás</button>
            <p class="calc-formula">elért ÷ össz × 100</p>
          </fieldset>
        </form>"""

DIFF_FORM = """
        <form class="calc" data-kind="difference" id="calc-diff">
          <fieldset>
            <legend>Két szám, nincs kiinduló és cél</legend>
            <label class="field">
              <span class="field-label" id="diff-a-label">Első szám</span>
              <input id="diff-a" name="a" type="text" inputmode="decimal" autocomplete="off" spellcheck="false" value="90" aria-labelledby="diff-a-label">
            </label>
            <p class="sentence">és</p>
            <label class="field">
              <span class="field-label" id="diff-b-label">Második szám</span>
              <input id="diff-b" name="b" type="text" inputmode="decimal" autocomplete="off" spellcheck="false" value="110" aria-labelledby="diff-b-label">
            </label>
            <p class="calc-result"><span class="calc-result-label">Eredmény:</span> <span class="calc-value"></span></p>
            <p class="calc-status"></p>
            <p class="visually-hidden" data-live aria-live="polite"></p>
            <button type="submit">Számolás</button>
            <p class="calc-formula">|első − második| ÷ átlag × 100</p>
          </fieldset>
        </form>"""

CHANGE_FORM = """
        <form class="calc" data-kind="change" id="calc-change">
          <fieldset>
            <legend>Százalékos változás</legend>
            <div class="modes" role="radiogroup" aria-label="Változás, növekedés vagy csökkenés">
              <label><input type="radio" name="change-kind" value="change" checked><span>Változás</span></label>
              <label><input type="radio" name="change-kind" value="increase"><span>Növekedés</span></label>
              <label><input type="radio" name="change-kind" value="decrease"><span>Csökkenés</span></label>
            </div>
            <label class="field">
              <span class="field-label" data-label="a" id="change-a-label">Eredeti érték</span>
              <input id="change-a" name="a" type="text" inputmode="decimal" autocomplete="off" spellcheck="false" value="80" aria-labelledby="change-a-label">
            </label>
            <label class="field">
              <span class="field-label" data-label="b" id="change-b-label">Új érték</span>
              <input id="change-b" name="b" type="text" inputmode="decimal" autocomplete="off" spellcheck="false" value="100" aria-labelledby="change-b-label">
            </label>
            <p class="calc-result"><span class="calc-result-label">Eredmény:</span> <span class="calc-value"></span></p>
            <p class="calc-status"></p>
            <p class="visually-hidden" data-live aria-live="polite"></p>
            <button type="submit">Számolás</button>
            <p class="calc-formula">(új − eredeti) ÷ |eredeti| × 100</p>
          </fieldset>
        </form>"""


def build_subpages():
    write_page(
        "pontszam-szazalek/",
        shell(
            "pontszam-szazalek/",
            "Pontszám százalék kalkulátor",
            "Elért és összpontból százalék. 42 a 50-ből 84%.",
            "Vizsgapont · elért ÷ össz × 100",
            hero_block(
                "Pontszám százalék kalkulátor",
                "Írd be az elért pontot és a dolgozaton szereplő maximumot.",
                MARKS_FORM,
            ),
            """
    <article>
      <section class="section band-white">
        <div class="container prose">
          <p>Csak akkor jó a százalék, ha a helyes maximumot osztod. Egy 20 pontos dolgozat és egy 80 pontos másik nem ugyanaz az egész.</p>
          <p>42 ÷ 50 = 0,84 → 84%. Ha másik íráson 64 pont jön 80-ból, az 80%. A két százalék nem átlaga 82%, hacsak nincs azonos súly.</p>
        </div>
      </section>
      <section class="section band-gold" id="miert-szazalek">
        <div class="container prose">
          <h2>Miért számít a százalék?</h2>
          <p>18 a 20-ból és 45 az 50-ből is 90%. A nyers pontkülönbség félrevezető lehet.</p>
          <p>Súlyozott átlagnál előbb minden részt százalékra váltasz, aztán a súlyokat alkalmazod. Ne add össze a nyers pontokat véletlen maximumokkal.</p>
        </div>
      </section>
      <section class="section band-mist">
        <div class="container prose">
          <h2>Példa három írásra</h2>
          <div class="table-scroll">
            <table>
              <thead><tr><th>Írás</th><th>Elért</th><th>Max</th><th>%</th></tr></thead>
              <tbody>
                <tr><td>Rövid</td><td>18</td><td>20</td><td>90%</td></tr>
                <tr><td>Közép</td><td>42</td><td>50</td><td>84%</td></tr>
                <tr><td>Hosszú</td><td>64</td><td>80</td><td>80%</td></tr>
              </tbody>
            </table>
          </div>
          <p>Egyenlő súlynál a három százalék átlaga 84,7%. Ha a hosszú dupla súlyú, a pontokat összeadva számolj: (18 + 42 + 64 + 64) ÷ (20 + 50 + 80 + 80).</p>
          <p>A <a href="../">fő kalkulátor</a> ugyanezt csinálja más feliratokkal.</p>
        </div>
      </section>
    </article>
            """,
            "../pontszam-szazalek/",
        ),
    )

    write_page(
        "szazalekos-kulonbseg/",
        shell(
            "szazalekos-kulonbseg/",
            "Százalékos különbség kalkulátor",
            "Két szám eltérése az átlagukhoz képest. 90 és 110 → 20%.",
            "Nincs kiinduló · különbség ÷ átlag × 100",
            hero_block(
                "Százalékos különbség",
                "Ha egyik szám sem „régi” vagy „új”, az átlaghoz viszonyítod a távolságot.",
                DIFF_FORM,
            ),
            """
    <article>
      <section class="section band-white">
        <div class="container prose">
          <p>90 és 110 különbsége 20. Az átlag 100, ezért a százalékos különbség 20%. Felcserélésnél ugyanaz marad.</p>
        </div>
      </section>
      <section class="section band-gold" id="keplet">
        <div class="container prose">
          <h2>Százalékos különbség képlet</h2>
          <p>|90 − 110| = 20. 20 ÷ 100 × 100 = 20%.</p>
          <p>A <a href="../szazalekos-valtozas/">változás kalkulátor</a> 90→110-re ~22,22%-ot ad, mert 20 ÷ 90. Más kérdés, más szám.</p>
        </div>
      </section>
    </article>
            """,
            "../szazalekos-kulonbseg/",
        ),
    )

    write_page(
        "szazalekos-valtozas/",
        shell(
            "szazalekos-valtozas/",
            "Százalékos változás kalkulátor",
            "Növekedés vagy csökkenés két érték között. 80-ról 100-ra 25%.",
            "Kiindulótól az új értékig",
            hero_block(
                "Százalékos változás",
                "Az első szám az alap. A jel mutatja, nőtt vagy csökkent.",
                CHANGE_FORM,
            ),
            """
    <article>
      <section class="section band-white">
        <div class="container prose">
          <p>80-ról 100-ra 25%, mert (100 − 80) ÷ 80. Vissza 100-ról 80-ra −20%, nem −25%.</p>
          <p>Inflációs és statisztikai hírekben is így számolnak: új mínusz régi, osztva a régivel.</p>
        </div>
      </section>
      <section class="section band-gold" id="keplet-valtozas">
        <div class="container prose">
          <h2>Változás képlete</h2>
          <p>(új − eredeti) ÷ eredeti × 100. Nulláról nem értelmezhető.</p>
        </div>
      </section>
      <section class="section band-mist" id="szazalekkal-valtoztat">
        <div class="container prose">
          <h2>Hogyan változtass egy számot százalékkal?</h2>
          <p>Válaszd a Növekedés vagy Csökkenés módot, ha csak a kiinduló szám és a százalék adott.</p>
          <p>50 + 20% = 60. Két egymás utáni kedvezmény nem adódik: 200 000 Ft-on 20%, majd 10% → 144 000 Ft.</p>
        </div>
      </section>
    </article>
            """,
            "../szazalekos-valtozas/",
        ),
    )

    write_page(
        "szazalek-keplet/",
        shell(
            "szazalek-keplet/",
            "Százalék képlet",
            "Rész, egész, súlyozott átlag, haszon – lépésről lépésre.",
            "Rész, egész, arány százban",
            hero_block("Százalék képlet", "Két számot tudsz, a harmadikat keresed. A képlet attól függ, melyik hiányzik.", ""),
            """
    <article>
      <section class="section band-white" id="alapkeplet">
        <div class="container prose">
          <p>Százalék = rész ÷ egész × 100. Rész = egész × százalék ÷ 100.</p>
          <div class="table-scroll">
            <table>
              <thead><tr><th>Tudod</th><th>Keresed</th><th>Művelet</th></tr></thead>
              <tbody>
                <tr><td>Százalék + egész</td><td>Rész</td><td>egész × százalék / 100</td></tr>
                <tr><td>Rész + egész</td><td>Százalék</td><td>rész / egész × 100</td></tr>
                <tr><td>Rész + százalék</td><td>Egész</td><td>rész / (százalék / 100)</td></tr>
              </tbody>
            </table>
          </div>
        </div>
      </section>
      <section class="section band-gold" id="sulyozott-atlag">
        <div class="container prose">
          <h2>Súlyozott százalék átlag</h2>
          <p>60% 50 főnél és 80% 150 főnél: (30 + 120) / 200 = 75%, nem a 60 és 80 sima átlaga.</p>
        </div>
      </section>
      <section class="section band-mist" id="haszon">
        <div class="container prose">
          <h2>Haszon százalék</h2>
          <p>Haszon = eladási − beszerzési ár. Beszerzésre: haszon/beszerzés×100. Eladásra: haszon/eladás×100 (árrés). Írd mellé, melyiket számolod.</p>
          <p>40 000 Ft beszerzés, 50 000 Ft eladás → 10 000 Ft haszon, 25% a beszerzésre, 20% az eladásra.</p>
        </div>
      </section>
      <section class="section band-white" id="egesz-szazaleka">
        <div class="container prose">
          <h2>Egész szám százaléka</h2>
          <p>25% a 200-ból: 0,25 × 200 = 50. A tizedest tartsd meg a szorzásig, ha a tört nem „szép”.</p>
          <p><a href="../">Számológép</a> a főoldalon ugyanezt megcsinálja.</p>
        </div>
      </section>
    </article>
            """,
            "../szazalek-keplet/",
        ),
    )

    write_page(
        "mi-a-szazalek/",
        shell(
            "mi-a-szazalek/",
            "Mi a százalék?",
            "A százalék százra vetített arány. 25% = 25 a 100-ból.",
            "Százanként · összehasonlítás",
            hero_block("Mi a százalék?", "Egy százalék egy század. 100% a teljes mennyiség.", ""),
            """
    <article>
      <section class="section band-white">
        <div class="container prose">
          <p>1/4, 0,25 és 25% ugyanaz. A részt az egészhez osztod, majd 100-zal szorzod.</p>
          <p>Magyarországon a boltban a % és az áfa (gyakran 27%) mindennapi fogalmak.</p>
        </div>
      </section>
      <section class="section band-gold" id="gyakori-mondatok">
        <div class="container prose">
          <h2>Gyakori mondatok</h2>
          <div class="table-scroll">
            <table>
              <thead><tr><th>Mondat</th><th>Mit írj be</th></tr></thead>
              <tbody>
                <tr><td>Mennyi a 20%-a 150-nek?</td><td>20% és 150 → 30</td></tr>
                <tr><td>30 az 150 hány %-a?</td><td>30 és 150 → 20%</td></tr>
                <tr><td>80-ról 100-ra változás?</td><td><a href="../szazalekos-valtozas/">Változás</a> → 25%</td></tr>
              </tbody>
            </table>
          </div>
        </div>
      </section>
    </article>
            """,
            "../mi-a-szazalek/",
        ),
    )

    write_page(
        "rolunk/",
        shell(
            "rolunk/",
            "Rólunk – Percentoria",
            "Ingyenes magyar százalék kalkulátor regisztráció nélkül.",
            "Kis kalkulátor · nincs fiók",
            hero_block("Rólunk", "A Percentoria böngészős százalék kalkulátor. Nincs fiók, nincs letöltés.", ""),
            """
    <article>
      <section class="section band-white">
        <div class="container prose">
          <p>A főoldalon három kérdésre válaszolunk: százalék egy számból, egy szám aránya a másikhoz, és változás két érték között. A többi oldal ugyanazt a matekot más felirattal adja.</p>
          <p>Az eredményt kézzel is ellenőrizheted: a gomb alatt ott a képlet. Kerekítés legfeljebb hat tizedesig történik a végén.</p>
          <p>A szövegekben magyar példákat használunk (Ft, 27% áfa, vizsgapont). A <a href="../sutik/">sütikről</a> külön írunk.</p>
        </div>
      </section>
    </article>
            """,
            "../rolunk/",
        ),
    )

    write_page(
        "sutik/",
        shell(
            "sutik/",
            "Sütik a percentoria.com-on",
            "Nincs hirdetési süti. A számolás a böngésződben fut.",
            "Nincs reklám süti",
            hero_block("Sütik", "Nincs bejelentkezés, nincs kosár, nincs harmadik fél hirdetése.", ""),
            """
    <article>
      <section class="section band-white">
        <div class="container prose">
          <p>A süti egy apró fájl, amit egy webhely a böngészőben tárolhat. Mi nem használunk ilyet követésre.</p>
          <p>A beírt számok a számításig a gépeden maradnak; nem küldjük szerverre fiókba, mert nincs fiók.</p>
          <p>A böngésző előzményei ettől függetlenek. Ha később beállítást mentünk, itt frissítjük a leírást.</p>
        </div>
      </section>
    </article>
            """,
            "../sutik/",
        ),
    )


def patch_home_article():
    index = ROOT / "index.html"
    art = (ROOT / "home_article.hu.html").read_text(encoding="utf-8")
    html = index.read_text(encoding="utf-8")
    html = re.sub(r"<article>.*?</article>", art.strip(), html, count=1, flags=re.DOTALL)
    footer_hu = """  <footer class="site-footer">
    <div class="container footer-grid">
      <div>
        <p class="footer-brand">Percentoria</p>
        <p>Ingyenes százalék kalkulátor: rész, százalék, egész vagy változás egy helyen.</p>
      </div>
      <nav class="footer-col" aria-label="Útmutató">
        <p class="footer-title">Útmutató</p>
        <ul>
          <li><a href="#mi-a-szazalek">Mit jelent a százalék?</a></li>
          <li><a href="#valtozas-es-kulonbseg">Változás és különbség</a></li>
          <li><a href="#szazalek-tort-dezimalis">Százalék és tizedes</a></li>
        </ul>
      </nav>
      <nav class="footer-col" aria-label="Témák">
        <p class="footer-title">Témák</p>
        <ul>
          <li><a href="#kedvezmeny-bor-afa">Kedvezmény és áfa</a></li>
          <li><a href="#gyakori-hibak">Gyakori hibák</a></li>
          <li><a href="#kapcsolodo-kalkulatorok">További kalkulátorok</a></li>
          <li><a href="mi-a-szazalek/">Mi a százalék?</a></li>
          <li><a href="rolunk/">Rólunk</a></li>
          <li><a href="sutik/">Sütik</a></li>
        </ul>
      </nav>
      <nav class="footer-col" aria-label="Források">
        <p class="footer-title">Források</p>
        <ul>
          <li><a href="https://www.ksh.hu/">KSH</a></li>
          <li><a href="https://nav.gov.hu/">NAV</a></li>
        </ul>
      </nav>
    </div>
    <div class="container">
      <p class="legal">© 2026 Percentoria · percentoria.com</p>
    </div>
  </footer>"""
    html = re.sub(r"<footer class=\"site-footer\">.*?</footer>", footer_hu, html, count=1, flags=re.DOTALL)
    index.write_text(html, encoding="utf-8")
    print("patched index.html article + footer")


def write_sitemap():
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(f"  <url><loc>{u}</loc><changefreq>monthly</changefreq></url>" for u in HU_URLS)
        + "\n</urlset>\n",
        encoding="utf-8",
    )
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: https://percentoria.com/sitemap.xml\n",
        encoding="utf-8",
    )


def remove_old_dirs():
    for name in OLD_DIRS:
        path = ROOT / name
        if path.exists():
            shutil.rmtree(path)
            print("removed", path)


if __name__ == "__main__":
    build_subpages()
    patch_home_article()
    write_sitemap()
    remove_old_dirs()
    print("done")