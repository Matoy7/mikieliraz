#!/usr/bin/env python3
"""Generates the site's HTML pages from one template so the header, footer and
head stay identical everywhere. Run:  python3 tools/build.py
Edit content here, not in the generated .html files."""
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent

FIRM = "אלירז מיכאל ושות׳"
FIRM_FULL = "אלירז מיכאל ושות׳ משרד רואי חשבון"
EMAIL = "office@eliraz.co.il"
PHONE = "04-8732323"
ADDRESS = "דרך עכו 80, קריית ביאליק"
WAZE = f"https://waze.com/ul?q={quote(ADDRESS, safe='')}&navigate=yes"
TEL = "tel:" + PHONE.replace("-", "")
DESC = "ראיית חשבון, ייעוץ וליווי פיננסי לעוסקים מורשים, פטורים זעירים, חברות ועמותות."

# Hero video: run tools/encode-hero-video.sh on the source clip, then set to True.
HERO_VIDEO = False


GUIDES = [
    {
        "slug": "exempt-or-registered",
        "title": "עוסק פטור או עוסק מורשה: מה ההבדל?",
        "excerpt": "הבחירה שמשפיעה על ההתנהלות העסקית כבר מהיום הראשון.",
        "image": "hero-photo",
        "p1": "עוסק פטור ועוסק מורשה הם סיווגים לצורכי מע״מ. הפטור מתייחס לגביית מע״מ בלבד, ולא לפטור ממס הכנסה או מביטוח לאומי. התאמת הסיווג תלויה בין היתר בתחום העיסוק ובמחזור הפעילות.",
        "h2": "לפני שמקבלים החלטה",
        "p2": "כדאי לבחון את סוג הלקוחות, ההוצאות והצפי לפעילות. יש מקצועות המחייבים רישום כעוסק מורשה ללא קשר למחזור. מומלץ לקבל ייעוץ אישי ולבדוק את הכללים והתקרות המעודכנים.",
    },
    {
        "slug": "capital-declaration",
        "title": "הצהרת הון: עושים סדר בתמונה המלאה",
        "excerpt": "מה כדאי להכין ואיך ניגשים לתהליך בצורה מסודרת.",
        "image": "about-office",
        "p1": "הצהרת הון מציגה תמונת מצב של הנכסים וההתחייבויות למועד מסוים, בהתאם לדרישת רשות המסים. הכנה מסודרת מתחילה באיסוף מסמכים ובבדיקת הנתונים.",
        "h2": "מתכוננים מראש",
        "p2": "ריכוז אישורי בנקים, מסמכי רכוש, הלוואות והשקעות מסייע לבנות תמונה מלאה. חשוב לשמור מסמכים תומכים ולהיעזר באיש מקצוע לבדיקת אופן הדיווח.",
    },
    {
        "slug": "starting-a-business",
        "title": "פותחים עסק? מתחילים עם בסיס נכון",
        "excerpt": "הצעדים החשבונאיים שכדאי להכיר לפני שיוצאים לדרך.",
        "image": "hero-photo",
        "p1": "פתיחת עסק היא הזדמנות לבנות הרגלים פיננסיים נכונים. לצד התוכנית העסקית, חשוב להסדיר את הרישום ברשויות הרלוונטיות ואת אופן התיעוד של ההכנסות וההוצאות.",
        "h2": "בונים שגרת עבודה",
        "p2": "בחירת מערכת להפקת מסמכים, הפרדה ומעקב אחר כספי העסק ותכנון תזרים הם בסיס חשוב. ליווי מותאם יסייע להבין אילו דיווחים נדרשים ומה מתאים לאופי הפעילות.",
    },
]

ARROW = '<svg class="btn__arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>'


def icon(name):
    return f'<span class="icon icon--{name}" aria-hidden="true"></span>'


def picture(p, name, alt, sizes, cls="", eager=False, widths=(960, 1600)):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (
        f'<picture>'
        f'<source type="image/webp" srcset="{", ".join(f"{p}assets/img/{name}-{w}.webp {w}w" for w in widths)}" sizes="{sizes}">'
        f'<img src="{p}assets/img/{name}-{widths[-1]}.jpg" srcset="{", ".join(f"{p}assets/img/{name}-{w}.jpg {w}w" for w in widths)}" sizes="{sizes}" alt="{alt}"{" class=" + chr(34) + cls + chr(34) if cls else ""} {load}>'
        f'</picture>'
    )


def head(p, title, description, base=""):
    return f"""<!DOCTYPE html>
<html lang="he" dir="rtl" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  {base}<title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#0a1c30">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="he_IL">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="{p}og-image.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/png" href="{p}favicon.png">
  <link rel="apple-touch-icon" href="{p}apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Assistant:wght@400;500;600&family=Heebo:wght@800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{p}assets/styles.css?v=dev">
  <script src="{p}assets/vendor/lenis.min.js?v=dev" defer></script>
  <script src="{p}assets/main.js?v=dev" defer></script>
</head>
<body>
<a class="skip-link" href="#main">דילוג לתוכן</a>"""


def header(p, home, solid=False):
    h = "" if home else p
    return f"""
<header class="site-header{' site-header--solid' if solid else ''}">
  <div class="container site-header__inner">
    <a class="brand" href="{p}" aria-label="{FIRM_FULL} — דף הבית">
      <picture><source srcset="{p}assets/img/logo.webp" type="image/webp"><img class="brand__logo" src="{p}assets/img/logo.png" alt="" width="165" height="144"></picture>
      <span class="brand__name"><strong>{FIRM}</strong><span>משרד רואי חשבון</span></span>
    </a>
    <nav class="nav" aria-label="ניווט ראשי">
      <ul class="nav__links">
        <li><a href="{h}#services">השירותים</a></li>
        <li><a href="{h}#about">אודות</a></li>
      </ul>
      <a class="btn btn--outline btn--sm" href="{h}#contact">יצירת קשר {ARROW}</a>
    </nav>
  </div>
</header>"""


def footer(p, home):
    h = "" if home else p
    guides = "\n".join(f'          <li><a href="{p}insights/{g["slug"]}/">{g["title"]}</a></li>' for g in GUIDES)
    return f"""
<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div class="footer-brand">
        <picture><source srcset="{p}assets/img/logo.webp" type="image/webp"><img class="brand__logo" src="{p}assets/img/logo.png" alt="" width="165" height="144"></picture>
        <p class="footer-brand__name">{FIRM}<span>משרד רואי חשבון</span></p>
      </div>
      <div class="footer-col">
        <h3>ניווט</h3>
        <ul>
          <li><a href="{h}#services">השירותים שלנו</a></li>
          <li><a href="{h}#about">אודות</a></li>
          <li><a href="{h}#process">תהליך העבודה</a></li>
          <li><a href="{h}#contact">יצירת קשר</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h3>ידע מקצועי</h3>
        <ul>
{guides}
        </ul>
      </div>
      <div class="footer-col">
        <h3>יצירת קשר</h3>
        <ul>
          <li><a href="{WAZE}" target="_blank" rel="noopener">{ADDRESS}</a></li>
          <li><a href="mailto:{EMAIL}"><bdi dir="ltr">{EMAIL}</bdi></a></li>
          <li><a href="{TEL}"><bdi dir="ltr">{PHONE}</bdi></a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© כל הזכויות שמורות - {FIRM_FULL}</p>
    </div>
  </div>
</footer>
</body>
</html>
"""


def section_head(eyebrow, title, tag="h2"):
    return f"""<div class="section-head reveal">
        <p class="eyebrow">{eyebrow}</p>
        <{tag} class="h2">{title}</{tag}>
      </div>"""


def home():
    p = ""
    if HERO_VIDEO:
        media = f"""<picture>
        <source media="(max-width: 860px)" srcset="assets/video/hero-poster-mobile.jpg">
        <img class="hero__poster" src="assets/video/hero-poster.jpg" alt="" fetchpriority="high">
      </picture>
      <video class="hero__video" muted loop playsinline disablepictureinpicture preload="none" aria-hidden="true" tabindex="-1"
             data-webm="assets/video/hero-1080.webm" data-mp4="assets/video/hero-1080.mp4" data-mobile="assets/video/hero-mobile.mp4"></video>"""
    else:
        media = picture(p, "hero-photo", "", "100vw", eager=True)
    services = [
        ("01", "business", "ליווי עסקים ועצמאיים"),
        ("02", "tax", "ייעוץ מס"),
        ("03", "reports", "דוחות שנתיים"),
        ("04", "bookkeeping", "הנהלת חשבונות"),
    ]
    cards = []
    for i, (num, ic, title) in enumerate(services):
        photo = picture(p, f"service-{ic}", "", "(max-width: 560px) 100vw, (max-width: 1080px) 50vw, 25vw", widths=(480, 960))
        cards.append(f"""        <li class="service reveal reveal-delay-{i}">
          {photo}
          <div class="service__top">
            <span class="service__icon">{icon(ic)}</span>
            <span class="service__num">{num}</span>
          </div>
          <div>
            <h3 class="h3 service__title">{title}</h3>
            <span class="service__rule" aria-hidden="true"></span>
          </div>
        </li>""")
    steps = [
        ("היכרות והבנת הצרכים", "לומדים להכיר את העסק, הפעילות והצרכים הפיננסיים."),
        ("התאמת השירות", "בוחנים את הצרכים ומתאימים את השירות המקצועי הנדרש."),
        ("טיפול וליווי מקצועי", "מעניקים שירות מקצועי, זמינות ושקיפות לאורך הדרך."),
        ("ליווי שוטף", "נשארים בקשר ומלווים את העסק לאורך זמן."),
    ]
    step_html = "\n".join(
        f"""        <li class="step">
          <span class="step__marker">{i:02d}</span>
          <h3 class="h3 step__title">{t}</h3>
          <p class="step__text">{d}</p>
        </li>""" for i, (t, d) in enumerate(steps, 1))
    nl = "\n"
    return f"""{head(p, FIRM_FULL, DESC)}
{header(p, True)}
<main id="main">

  <section class="hero on-dark" aria-label="{FIRM}">
    <div class="hero__media{' hero__media--video' if HERO_VIDEO else ''}">
      {media}
    </div>
    <div class="container">
      <div class="hero__content">
        <p class="eyebrow reveal">ראיית חשבון · ייעוץ מס · ליווי פיננסי</p>
        <h1 class="hero__title reveal reveal-delay-1">
          <span class="display">{FIRM}</span>
          <span class="subtitle">משרד רואי חשבון</span>
        </h1>
        <p class="lead hero__lead reveal reveal-delay-2">ראיית חשבון, ייעוץ וליווי פיננסי<br>לעוסקים מורשים, פטורים זעירים, חברות ועמותות.</p>
        <div class="hero__actions reveal reveal-delay-3">
          <a class="btn btn--lg" href="#contact">יצירת קשר {ARROW}</a>
        </div>
      </div>
    </div>
    <div class="hero__contact">
      <div class="container">
        <ul class="reveal reveal-delay-3" aria-label="פרטי התקשרות">
          <li><a href="{TEL}">{icon("phone")}<bdi dir="ltr">{PHONE}</bdi></a></li>
          <li><a href="{WAZE}" target="_blank" rel="noopener">{icon("pin")}{ADDRESS}</a></li>
        </ul>
      </div>
    </div>
  </section>

  <section class="section bg-offwhite" id="services">
    <div class="container">
      {section_head("השירותים", "השירותים שלנו")}
      <ul class="services">
{nl.join(cards)}
      </ul>
    </div>
  </section>

  <section class="section bg-white" id="about">
    <div class="container about">
      <div class="about__text reveal">
        <div class="stack">
          <p class="eyebrow">אודות המשרד</p>
          <h2 class="h2">אודות</h2>
        </div>
        <div class="about__body">
          <p class="lead">משרד אלירז הוא משרד רואי חשבון קטן ובוטיקי שמעניק שירות אישי ומקצועי לעוסקים מורשים, פטורים זעירים, חברות ועמותות.</p>
          <p class="muted">אני מאמין בשירות זמין, שקיפות ויחס אישי, עם דגש על הבנה מעמיקה של הצרכים הייחודיים של כל לקוח וליווי לאורך כל הדרך.</p>
        </div>
      </div>
      <figure class="about__media reveal reveal-delay-1">
        {picture(p, "hero-photo", "משרד אלירז מיכאל ושות׳", "(max-width: 860px) 100vw, 50vw")}
      </figure>
    </div>
  </section>

  <section class="section bg-navy on-dark" id="process">
    <div class="container">
      {section_head("תהליך העבודה", "ליווי מקצועי, מהצעד הראשון")}
      <ol class="process">
{step_html}
      </ol>
    </div>
  </section>

  <section class="section bg-offwhite" id="contact">
    <div class="container contact">
      <div class="contact__info reveal">
        {section_head("צרו קשר", "יצירת קשר")}
        <ul class="contact__list">
          <li><a class="contact-item" href="{WAZE}" target="_blank" rel="noopener" aria-label="ניווט בוויז אל {ADDRESS}">
            <span class="contact-item__icon"><img src="assets/img/waze.png" alt="" width="72" height="72"></span>
            <span class="contact-item__label">כתובת</span>
            <span class="contact-item__value">{ADDRESS}</span>
          </a></li>
          <li><a class="contact-item" href="mailto:{EMAIL}">
            <span class="contact-item__icon">{icon("mail")}</span>
            <span class="contact-item__label">דואר אלקטרוני</span>
            <span class="contact-item__value"><bdi dir="ltr">{EMAIL}</bdi></span>
          </a></li>
          <li><a class="contact-item" href="{TEL}">
            <span class="contact-item__icon">{icon("phone")}</span>
            <span class="contact-item__label">טלפון</span>
            <span class="contact-item__value"><bdi dir="ltr">{PHONE}</bdi></span>
          </a></li>
        </ul>
      </div>
      <div class="contact__form form-card reveal reveal-delay-1">
        <h3 class="h3">השאירו הודעה</h3>
        <form class="form" id="contact-form" data-to="{EMAIL}" novalidate>
          <label class="field"><span class="field__label">שם מלא</span><input class="field__control" type="text" name="name" autocomplete="name" required></label>
          <label class="field"><span class="field__label">טלפון</span><input class="field__control" type="tel" name="phone" autocomplete="tel" dir="ltr"></label>
          <label class="field"><span class="field__label">במה נוכל לעזור?</span><textarea class="field__control" name="message"></textarea></label>
          <p class="form__note" aria-live="polite"></p>
          <button class="btn btn--navy" type="submit">שליחה {ARROW}</button>
        </form>
      </div>
    </div>
  </section>

</main>
{footer(p, True)}"""


def guide_page(g):
    p = "../../"
    others = "\n".join(
        f"""        <a class="guide" href="{p}insights/{o['slug']}/"><span class="eyebrow">ידע מקצועי</span><span class="h3">{o['title']}</span><span class="muted">{o['excerpt']}</span><span class="guide__more">לקריאה {ARROW}</span></a>"""
        for o in GUIDES if o is not g)
    return f"""{head(p, f"{g['title']} | {FIRM_FULL}", g['excerpt'])}
{header(p, False, solid=True)}
<main id="main">
  <section class="page-hero on-dark">
    <div class="container stack">
      <p class="breadcrumb"><a href="{p}">דף הבית</a> / ידע מקצועי</p>
      <h1 class="h2">{g['title']}</h1>
    </div>
  </section>
  <article class="article">
    <div class="article__inner">
      <div class="article__image">{picture(p, g['image'], "", "(max-width: 860px) 100vw, 760px", eager=True)}</div>
      <div class="article__body">
        <p class="lead">{g['p1']}</p>
        <h2 class="h3">{g['h2']}</h2>
        <p>{g['p2']}</p>
        <p class="article__note">המידע כללי בלבד ואינו מחליף ייעוץ מקצועי אישי.</p>
      </div>
      <div class="article__cta">
        <p class="h3">רוצים לבדוק מה מתאים לעסק שלכם?</p>
        <a class="btn btn--navy" href="{p}#contact">יצירת קשר {ARROW}</a>
      </div>
    </div>
  </article>
  <section class="section section--compact bg-offwhite">
    <div class="container">
      <div class="section-head"><p class="eyebrow">מדריכים נוספים</p></div>
      <div class="guides">
{others}
      </div>
    </div>
  </section>
</main>
{footer(p, False)}"""


def not_found():
    p = "/mikieliraz/"
    return f"""{head(p, f"הדף לא נמצא | {FIRM_FULL}", DESC)}
<main id="main" class="notfound">
  <div>
    <p class="display">404</p>
    <p class="lead">הדף שחיפשתם לא נמצא.</p>
    <a class="btn btn--lg" href="{p}">חזרה לדף הבית {ARROW}</a>
  </div>
</main>
</body>
</html>
"""


def write(rel, html):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")
    print("wrote", rel)


write("index.html", home())
for g in GUIDES:
    write(f"insights/{g['slug']}/index.html", guide_page(g))
write("404.html", not_found())
