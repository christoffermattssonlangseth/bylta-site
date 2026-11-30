#!/usr/bin/env python3
"""Builds bylta.app's pages from tools/text_sv.py and tools/text_en.py.

Edit the text files (or the templates below) and run:  python3 tools/build.py
Swedish goes to the site root, English to en/.
"""
import importlib.util, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.T

ICONS = """<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
<symbol id="i-phone" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 5.5h2"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
<symbol id="i-mail" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/></symbol>
</defs></svg>"""

def head(t, p, page, title, desc, canonical, alt_href):
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="sv" href="https://bylta.app/{page['sv']}">
<link rel="alternate" hreflang="en" href="https://bylta.app/en/{page['en']}">
<meta name="theme-color" content="#121826">
<link rel="icon" href="{p}assets/logo.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}images/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Bylta">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="https://bylta.app/images/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{p}fonts/libre-franklin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p}fonts/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}style.css">
<script>try{{var t=localStorage.getItem("bylta-theme");if(t==="light"||t==="dark")document.documentElement.setAttribute("data-color-scheme",t)}}catch(e){{}}</script>
<script src="{p}site.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
{ICONS}
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{t['home']}"><img src="{p}images/apple-touch-icon.png" alt="" width="32" height="32">Bylta</a>
    <nav class="nav" aria-label="{t['nav_label']}">
      <a class="wide" href="{t['home']}#try">{t['nav_try']}</a>
      <a class="wide" href="{t['home']}#features">{t['nav_features']}</a>
      <a class="wide" href="{t['home']}#bayes">{t['nav_bayes']}</a>
      <a href="{alt_href}" hreflang="{t['other_lang']}" lang="{t['other_lang']}">{t['other_lang_name']}</a>
      <button type="button" class="theme-toggle" data-theme-toggle aria-label="{t['theme']}" title="{t['theme']}"><span aria-hidden="true">◐</span></button>
      <a class="btn btn-small" href="{t['home']}#get">{t['nav_get']}</a>
    </nav>
  </div>
  <div class="read-progress" aria-hidden="true"></div>
</header>
"""

def closing(t, p):
    return f"""
<section class="closing" id="get">
  <canvas class="hero-canvas" aria-hidden="true" style="opacity:.35"></canvas>
  <div class="wrap" style="position:relative">
    <div class="section-head reveal">
      <p class="kicker" style="color:var(--teal-soft)">{t['get_kicker']}</p>
      <h2>{t['get_title']}</h2>
      <p class="lead">{t['get_lead']}</p>
      <div class="cta-row">
        <a class="btn btn-wool" href="mailto:hej@bylta.app?subject={t['mail_subject']}"><svg class="i" aria-hidden="true"><use href="#i-mail"/></svg><span>{t['get_cta']}<small>hej@bylta.app</small></span></a>
      </div>
    </div>
    <div class="closing-grid">
      <div><h3>Bylta</h3><a href="{t['home']}#try">{t['nav_try']}</a><a href="{t['home']}#features">{t['nav_features']}</a><a href="{t['home']}#bayes">{t['nav_bayes']}</a></div>
      <div><h3>{t['help']}</h3><a href="{t['support_href']}">{t['support']}</a><a href="mailto:hej@bylta.app">hej@bylta.app</a></div>
      <div><h3>{t['privacy']}</h3><a href="{t['privacy_href']}">{t['privacy_link']}</a><a href="{t['home']}#privacy">{t['privacy_short']}</a></div>
    </div>
    <div class="foot"><span>{t['made_by']}</span><span>{t['weather_credit']}</span></div>
  </div>
</section>
</body>
</html>
"""

def index(t, p):
    feats = "\n".join(
        f"""      <article class="cell{(' ' + c) if c else ''} reveal"><div class="ico" aria-hidden="true">{ico}</div><h3>{h}</h3><p>{body}</p>{extra}</article>"""
        for ico, h, body, c, extra in t["features"])
    story = "\n".join(f"""      <article class="reveal"><p class="time">{a}</p><p>{b}</p></article>""" for a, b in t["story"])
    signals = "\n".join(f"""      <div class="signal reveal"><h3>{a}</h3><p>{b}</p></div>""" for a, b in t["signals"])
    learned = "\n".join(f"""        <li><span class="n">{i}</span><span><b>{a}</b> {b}</span></li>""" for i, (a, b) in enumerate(t["learned"], 1))
    privacy = "\n".join(f"""      <article class="reveal"><h3>{a}</h3><p>{b}</p></article>""" for a, b in t["privacy_cards"])
    works = "".join(f"<li>{w}</li>" for w in t["works"])
    meta = "".join(f"<span>{m}</span>" for m in t["hero_meta"])
    page = {"sv": "", "en": ""}
    return head(t, p, page, t["title"], t["desc"], t["canonical"], t["alt_home"]) + f"""
<div class="band hero">
  <canvas class="hero-canvas" aria-hidden="true"></canvas>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <a class="pill" href="#bayes"><b>{t['pill_b']}</b>{t['pill']} <span aria-hidden="true">→</span></a>
      <h1>{t['h1']}</h1>
      <p class="lead">{t['lead']}</p>
      <div class="cta-row">
        <a class="btn btn-wool" href="#get"><svg class="i" aria-hidden="true"><use href="#i-phone"/></svg><span>{t['cta1']}<small>{t['cta1_small']}</small></span></a>
        <a class="btn btn-ghost" href="#try"><svg class="i" aria-hidden="true"><use href="#i-arrow"/></svg><span>{t['cta2']}<small>{t['cta2_small']}</small></span></a>
      </div>
      <p class="hero-meta">{meta}</p>
    </div>
    <div class="hero-art">
      <div class="phone tilt"><img src="{p}images/{t['shot']}-today.jpg" width="1100" height="2389" alt="{t['shot_alt']}" fetchpriority="high"></div>
      <div class="float float-a">{t['float_a']}</div>
      <div class="float float-b">{t['float_b']}</div>
    </div>
  </div>
</div>

<main id="main">
  <section class="works" aria-label="{t['works_label']}">
    <div class="wrap"><p>{t['works_label']}</p><ul>{works}</ul></div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="section-head center reveal">
        <p class="kicker">{t['story_kicker']}</p>
        <h2>{t['story_title']}</h2>
        <p class="lead" style="margin-inline:auto">{t['story_lead']}</p>
      </div>
      <div class="story">
{story}
      </div>
    </div>
  </section>

  <section class="section section-alt" id="try">
    <div class="wrap">
      <div class="section-head reveal">
        <p class="kicker">{t['try_kicker']}</p>
        <h2>{t['try_title']}</h2>
        <p class="lead">{t['try_lead']}</p>
      </div>
      <div class="try">
        <form class="controls reveal" data-try onsubmit="return false">
          <div class="control"><label for="temp">{t['c_temp']} <output>+1 °C</output></label><input id="temp" name="temp" type="range" min="-12" max="26" step="1" value="1"><div class="ends"><span>−12 °C</span><span>+26 °C</span></div></div>
          <div class="control"><label for="rain">{t['c_rain']} <output>40 %</output></label><input id="rain" name="rain" type="range" min="0" max="100" step="5" value="40"><div class="ends"><span>0 %</span><span>100 %</span></div></div>
          <div class="control"><label for="wind">{t['c_wind']} <output>3 m/s</output></label><input id="wind" name="wind" type="range" min="0" max="14" step="1" value="3"><div class="ends"><span>{t['c_calm']}</span><span>{t['c_gale']}</span></div></div>
          <div class="control"><label for="child">{t['c_child']} <output></output></label><input id="child" name="child" type="range" min="-3" max="3" step="0.5" value="0"><div class="ends"><span>{t['c_cold']}</span><span>{t['c_warm']}</span></div></div>
        </form>
        <div class="reveal">
          <div class="card" data-try-card aria-live="polite">
            <div class="card-top">
              <div class="card-icon" aria-hidden="true">☂️</div>
              <div><div class="card-name">{t['try_child']}</div><div class="card-title">…</div></div>
              <svg class="ring" viewBox="0 0 54 54" aria-hidden="true"><circle class="bg" cx="27" cy="27" r="22"/><circle class="fg" cx="27" cy="27" r="22"/><text x="27" y="27">–</text></svg>
            </div>
            <div class="posterior"><div class="t">{t['try_posterior']}</div><div class="posterior-rows"></div></div>
            <p class="why"></p>
          </div>
          <p class="try-note">{t['try_note']}</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="features">
    <div class="wrap">
      <div class="section-head reveal">
        <p class="kicker">{t['feat_kicker']}</p>
        <h2>{t['feat_title']}</h2>
      </div>
      <div class="bento">
{feats}
      </div>
    </div>
  </section>

  <section class="section section-alt">
    <div class="wrap">
      <div class="section-head reveal">
        <p class="kicker">{t['sig_kicker']}</p>
        <h2>{t['sig_title']}</h2>
        <p class="lead">{t['sig_lead']}</p>
      </div>
      <div class="signals">
{signals}
      </div>
    </div>
  </section>

  <section class="section band" id="bayes">
    <div class="wrap bayes-grid">
      <div class="reveal">
        <p class="kicker" style="color:var(--teal-soft)">{t['bayes_kicker']}</p>
        <h2>{t['bayes_title']}</h2>
        <p class="lead">{t['bayes_lead']}</p>
        <ul class="learned">
{learned}
        </ul>
      </div>
      <div class="hero-art reveal">
        <div class="phone"><img src="{p}images/{t['shot']}-model.jpg" width="1100" height="2389" alt="{t['model_alt']}" loading="lazy"></div>
      </div>
    </div>
  </section>

  <section class="section" id="privacy">
    <div class="wrap">
      <div class="section-head reveal">
        <p class="kicker">{t['priv_kicker']}</p>
        <h2>{t['priv_title']}</h2>
        <p class="lead">{t['priv_lead']}</p>
      </div>
      <div class="split">
{privacy}
      </div>
    </div>
  </section>
</main>
""" + closing(t, p)

def prose(t, p, key, page):
    title, desc, body = t[key]
    canonical = f"https://bylta.app/{'' if t['lang'] == 'sv' else 'en/'}{page[t['lang']]}"
    alt = (f"en/{page['en']}" if t["lang"] == "sv" else f"../{page['sv']}")
    return head(t, p, page, title, desc, canonical, alt) + f"""
<main id="main" class="wrap prose">
{body}
</main>
""" + closing(t, p)

def main():
    for lang in ("sv", "en"):
        t = load(f"text_{lang}")
        out = ROOT if lang == "sv" else ROOT / "en"
        p = "" if lang == "sv" else "../"
        (out / "index.html").write_text(index(t, p))
        (out / t["privacy_href"].split("/")[-1].split("#")[0]).write_text(prose(t, p, "privacy_page", {"sv": "integritet.html", "en": "privacy.html"}))
        (out / "support.html").write_text(prose(t, p, "support_page", {"sv": "support.html", "en": "support.html"}))
    print("built")

if __name__ == "__main__":
    main()
