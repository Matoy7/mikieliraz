#!/usr/bin/env python3
"""Generates the site's HTML pages from one template so the header, footer and
head stay identical everywhere. Run:  python3 tools/build.py
Edit content here, not in the generated .html files."""
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent

FIRM = "אלירז מיכאל ושות׳"
FIRM_FULL = "אלירז מיכאל ושות׳ משרד רואי חשבון"
SITE_URL = "https://eliraz.co.il/"  # canonical address; share previews need absolute URLs
EMAIL = "office@eliraz.co.il"
PHONE = "04-8732323"
ADDRESS = "דרך עכו 80, קריית ביאליק"
WAZE = f"https://waze.com/ul?q={quote(ADDRESS, safe='')}&navigate=yes"
TEL = "tel:" + PHONE.replace("-", "")
DESC = "ראיית חשבון, ייעוץ וליווי פיננסי לעוסקים מורשים, עוסקים פטורים, עסקים זעירים, חברות ועמותות."

# Hero video: run tools/encode-hero-video.sh on the source clip, then set to True.
HERO_VIDEO = True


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


def head(p, title, description, base="", url=None):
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
  <meta property="og:site_name" content="{FIRM_FULL}">
  <meta property="og:url" content="{url or SITE_URL}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="{SITE_URL}og-image.jpg?v=2">
  <meta property="og:image:secure_url" content="{SITE_URL}og-image.jpg?v=2">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{FIRM_FULL}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{SITE_URL}og-image.jpg?v=2">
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


CHECK = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8.5l3.2 3L13 4.5"/></svg>'

def logo(p, cls="brand__logo"):
    return f'<picture><source srcset="{p}assets/img/logo.webp" type="image/webp"><img class="{cls}" src="{p}assets/img/logo.png" alt="" width="165" height="144"></picture>'


def header(p):
    return f"""
<header class="site-header">
  <div class="container site-header__inner">
    <div class="brand">{logo(p)}<span class="brand__name">{FIRM}</span></div>
    <a class="btn" href="{TEL}">יצירת קשר</a>
  </div>
</header>"""


def footer(p):
    return f"""
<footer class="site-footer" id="contact">
  <div class="container cta">
    <h2 class="h2 split">הצעד הבא שלך מתחיל בשיחה.</h2>
    <p class="lead fade-up" style="--d:200ms">נשמח להכיר אותך, לשמוע על העסק ולהבין איך נוכל לעזור. משאירים פרטים, ומתחילים להכיר.</p>
    <a class="btn fade-up" style="--d:300ms" href="{TEL}">התקשרו: <bdi dir="ltr">{PHONE}</bdi></a>
  </div>
  <div class="footer-card fade-up">
    <div class="footer-top">
      <div class="footer-brand">
        <div class="brand">{logo(p)}<span class="brand__name">{FIRM}</span></div>
        <p>{DESC}</p>
      </div>
      <div class="footer-col"><h3>יצירת קשר</h3><ul>
        <li><a href="{WAZE}" target="_blank" rel="noopener">{ADDRESS}</a></li>
        <li><a href="mailto:{EMAIL}"><bdi dir="ltr">{EMAIL}</bdi></a></li>
        <li><a href="{TEL}"><bdi dir="ltr">{PHONE}</bdi></a></li>
      </ul></div>
    </div>
    <p class="footer-legal">© כל הזכויות שמורות - {FIRM_FULL}</p>
    <div class="wordmark" aria-hidden="true">אלירז</div>
  </div>
</footer>
</body>
</html>
"""


def bars_widget(title, sub, pill):
    months = ["יול", "אוג", "ספט", "אוק", "נוב", "דצמ"]
    heights = [25, 31, 40, 69, 100, 100]
    bars = "".join(f'<i class="{"hi" if k >= 4 else ""}" style="height:{v}%"></i>' for k, v in enumerate(heights))
    labels = "".join(f"<span>{m}</span>" for m in months)
    return f"""<div class="widget" aria-hidden="true">
            <div class="widget__head"><span class="h6">{title}</span><span class="pill">↗ {pill}</span></div>
            <p class="widget__sub">{sub}</p>
            <div class="bars">{bars}</div><div class="bars-labels">{labels}</div>
          </div>"""


def status_widget(title, rows):
    items = "".join(f'<li><span>{a}</span><b class="{"ok" if ok else ""}">{s}</b></li>' for a, s, ok in rows)
    return f"""<div class="widget" aria-hidden="true">
            <div class="widget__head"><span class="h6">{title}</span><span class="pill">✓ מעודכן</span></div>
            <ul class="status">{items}</ul>
          </div>"""


HERO_LIST = [
    "ראיית חשבון", "חברות", "עצמאים", "עוסק פטור", "עסק זעיר", "עמותות", "הנהלת חשבונות",
    "משכורות", "החזרי מס", "דוחות לרשויות", "ייעוץ וליווי פיננסי", "ליווי בהשגת הלוואות", "ייצוג מול רשויות המס",
]

SERVICES = [
    {
        "icon": "business", "title": "ליווי עסקים ועצמאיים", "img": "service-business",
        "text": "מהרעיון הראשון, דרך פתיחת התיקים ועד לבניית שגרת עבודה פיננסית נכונה.",
        "bullets": [
            "בחירת סוג העוסק המתאים (עצמאי, פטור, זעיר, מורשה, חברה בע״מ)",
            "פתיחת תיקים ברשויות",
            "ליווי שוטף ותכנון תזרים",
            "דיווחים שוטפים ושנתיים",
            "ייעוץ בקבלת החלטות עסקיות",
        ],
        "widget": None,
    },
    {
        "icon": "tax", "title": "ייעוץ מס", "img": "service-tax",
        "text": "בחינה של האפשרויות העומדות בפניך ותכנון אחראי המותאם לפעילות ולמטרות שלך.",
        "bullets": ["תכנון מס שנתי", "בחינת הטבות וזיכויים", "מענה לפניות רשויות המס", "ליווי בהחלטות עסקיות"],
        "widget": lambda: bars_widget("תכנון מס", "תמונה חודשית", "מעודכן"),
    },
    {
        "icon": "reports", "title": "דוחות שנתיים", "img": "service-reports",
        "text": "הכנה והגשה של דוחות שנתיים תוך הקפדה על לוחות זמנים:",
        "bullets": ["דוחות שנתיים לעצמאים", "דוחות כספיים לחברות", "הצהרת עוסק פטור ועסק זעיר", "דוחות שכר - 126/856", "הצהרות הון"],
        "widget": lambda: status_widget("סטטוס דיווחים", [("דוח שנתי", "הוגש", True), ("הצהרת הון", "בהכנה", False), ("דוח כספי", "הושלם", True)]),
    },
    {
        "icon": "bookkeeping", "title": "הנהלת חשבונות", "img": "service-bookkeeping",
        "text": "ניהול שוטף ומסודר של ספרי העסק, מעקב ודיווח לרשויות המס, כדי שתמיד תהיה לך תמונה ברורה.",
        "bullets": ["רישום וניהול חשבונות", "דיווחי מע״מ ומקדמות", "התאמות בנקים", "שירותי חשבות שכר"],
        "widget": lambda: bars_widget("הנהלת חשבונות", "רישום חודשי", "בזמן"),
    },
]

AUDIENCE = [
    ("עצמאים ובעלי מקצועות חופשיים", "service-business"),
    ("עסקים קטנים ובינוניים", "hero-photo"),
    ("חברות בע״מ", "service-reports"),
    ("עמותות", "service-bookkeeping"),
    ("יזמים בתחילת הדרך", "service-tax"),
]

WHY = [
    {"title": "תחומי שירות", "text": "ליווי עסקים ועצמאיים, ייעוץ מס, דוחות שנתיים והנהלת חשבונות — במקום אחד."},
    {"icon": "business", "title": "שירות אישי ומקצועי", "text": "משרד קטן ובוטיקי, עם יחס אישי והבנה מעמיקה של הצרכים הייחודיים של כל לקוח."},
    {"title": "משרד רואי חשבון", "text": DESC},
    {"icon": "tax", "title": "זמינות ושקיפות", "text": "לא רק כשמגיע מועד הדוח. כתובת מקצועית לאורך כל השנה."},
    {"title": "ליווי לאורך כל הדרך", "text": "מכירים אותך בשם, מבינים את הצרכים ומתאימים את הפתרון."},
    {"icon": "tech", "title": "שימוש בטכנולוגיות מהשורה הראשונה בתחום", "text": "תוכנות מתקדמות, עבודה דיגיטלית ובענן ודיווח מקוון לרשויות, לחיסכון בזמן ובניירת."},
]

FAQ = [
    ("אילו שירותים המשרד מעניק?",
     "הנהלת חשבונות, שירותי חשבות שכר, דוחות שנתיים והצהרות הון, ייעוץ ותכנון מס, ליווי עצמאים, עוסקים פטורים ועסקים זעירים, פתיחת עסקים ושירותים לחברות בע״מ."),
    ("עם מי אתם עובדים?",
     "עם עוסקים מורשים, עוסקים פטורים ועסקים זעירים, חברות ועמותות — מעצמאים ויזמים בתחילת הדרך ועד עסקים וחברות פעילים."),
    ("מה ההבדל בין עוסק פטור לעוסק מורשה?",
     "עוסק פטור ועוסק מורשה הם סיווגים לצורכי מע״מ. הפטור מתייחס לגביית מע״מ בלבד, ולא לפטור ממס הכנסה או מביטוח לאומי. התאמת הסיווג תלויה בין היתר בתחום העיסוק ובמחזור הפעילות."),
    ("מה זו הצהרת הון ואיך מתכוננים אליה?",
     "הצהרת הון מציגה תמונת מצב של הנכסים וההתחייבויות למועד מסוים, בהתאם לדרישת רשות המסים. ריכוז אישורי בנקים, מסמכי רכוש, הלוואות והשקעות מסייע לבנות תמונה מלאה."),
    ("איך מתחילים לעבוד יחד?",
     "בשיחת היכרות: לומדים להכיר את העסק, הפעילות והצרכים הפיננסיים, מתאימים את השירות הנדרש — ומשם ממשיכים בליווי שוטף לאורך זמן."),
]


def home():
    p = ""
    if HERO_VIDEO:
        media = """<picture>
        <source media="(max-width: 809px)" srcset="assets/video/hero-poster-mobile.jpg">
        <img class="hero__poster" src="assets/video/hero-poster.jpg" alt="" fetchpriority="high">
      </picture>
      <video class="hero__video" muted loop playsinline disablepictureinpicture preload="none" aria-hidden="true" tabindex="-1"
             data-webm="assets/video/hero-1080.webm" data-mp4="assets/video/hero-1080.mp4" data-mobile="assets/video/hero-mobile.mp4"></video>"""
    else:
        media = picture(p, "hero-photo", "", "100vw", eager=True)

    hero_list = "".join(f"<li>{t}</li>" for t in HERO_LIST)
    ticks = "".join("<i></i>" for _ in range(32))
    marquee_items = ["עוסקים מורשים", "עוסקים פטורים", "עסקים זעירים", "חברות בע״מ", "עמותות", "עצמאים", "יזמים", "בעלי מקצועות חופשיים"]
    marquee = "".join(f"<span>{m}</span>" for m in marquee_items * 2)

    tabs = "".join(f'<button type="button" role="tab" aria-selected="false">{s["title"]}</button>' for s in SERVICES)
    panels = []
    for s in SERVICES:
        bullets = "".join(f"<li>{b}</li>" for b in s["bullets"])
        panels.append(f"""        <article class="panel" role="tabpanel">
          <div class="panel__text">
            <span class="panel__icon"><span class="icon icon--{s['icon']}"></span></span>
            <h3 class="h4">{s['title']}</h3>
            <p>{s['text']}</p>
            <ul class="bullets">{bullets}</ul>
          </div>
          <div class="panel__media">
            {picture(p, s['img'], '', '(max-width: 809px) 100vw, 530px', widths=(480, 960))}
            {s['widget']() if s['widget'] else ''}
          </div>
        </article>""")

    audience = "".join(f"""<li class="ind-card rise" style="--i:{k}"><h3 class="h6">{t}</h3><div class="ind-card__img">{picture(p, img, '', '(max-width: 809px) 50vw, 232px', widths=(480, 960) if img.startswith('service') else (960, 1600))}</div></li>""" for k, (t, img) in enumerate(AUDIENCE))

    why = []
    for k, w in enumerate(WHY):
        top = f'<span class="icon icon--{w["icon"]} why-card__icon"></span>' if "icon" in w else '<span class="why-card__icon" aria-hidden="true"></span>'
        why.append(f"""<li class="why-card" style="--k:{(len(WHY) - 1) / 2 - k:g}">{top}<h3 class="h5">{w['title']}</h3><p>{w['text']}</p></li>""")


    faq = "".join(f"""<div class="faq__item fade-up" style="--d:{k * 70}ms">
          <button class="faq__q" type="button" aria-expanded="false">{q}<i aria-hidden="true"></i></button>
          <div class="faq__a"><div><p>{a}</p></div></div>
        </div>""" for k, (q, a) in enumerate(FAQ))

    nl = "\n"
    return f"""{head(p, FIRM_FULL, DESC)}
{header(p)}
<main id="main">

  <section class="hero" aria-label="{FIRM}">
    <a class="ye-bar" href="{YEAR_END_SLUG}/">
      <span class="ye-bar__confetti" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span>
      <span class="ye-bar__pill">חדש</span>
      <svg class="ye-bar__spark" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 1.5l2.2 6.6 6.8 2.2-6.8 2.3L12 19.2l-2.2-6.6-6.8-2.3 6.8-2.2zM19.5 15.5l.9 2.4 2.4.9-2.4.9-.9 2.4-.9-2.4-2.4-.9 2.4-.9z"/></svg>
      <span class="ye-bar__text"><span class="ye-bar__long">סוף שנת 2026: מה כדאי לבדוק לפני שהשנה נגמרת</span><span class="ye-bar__short">סוף שנת 2026: מה לבדוק</span></span>
      {ARROW}
    </a>
    <div class="hero__media">
      {media}
    </div>
    <div class="container hero__inner">
      <div class="hero__content">
        <p class="tags fade-up"><span>ראיית חשבון</span><i></i><span>ייעוץ מס</span><i></i><span>ליווי פיננסי</span></p>
        <h1 class="h1 hero__title split" style="--d:100ms"><span>{FIRM}</span> <span class="hero__title-sub">משרד רואי חשבון</span></h1>
        <p class="hero__exp fade-up" style="--d:400ms">משרד רואה חשבון עם 40 שנות ניסיון</p>
        <ul class="hero__list fade-up" style="--d:500ms">{hero_list}</ul>
        <div class="hero__actions fade-up" style="--d:650ms"><a class="btn" href="{TEL}">יצירת קשר</a></div>
      </div>
    </div>
  </section>

  <div class="stack">
    <section class="mission" aria-labelledby="mission-title">
      <div class="container">
        <h2 class="h3 mission__title split" id="mission-title">עוזרים לעסקים לקבל החלטות פיננסיות טובות יותר</h2>
        <div class="mission__grid">
          <div class="mcard mcard--yellow fade-up">
            <h3 class="h6">קשר ארוך טווח</h3>
            <p class="mcard__text">ליווי שוטף, זמינות ויחס אישי — לצד העסק לאורך כל הדרך, לא רק כשמגיע מועד הדוח.</p>
          </div>
          <div class="mcard mcard--dark fade-up" style="--d:100ms">
            <h3 class="h6">תהליך עבודה ברור</h3>
            <div>
              <div class="steps__labels"><span>היכרות</span><span>התאמה</span><span>טיפול</span><span>ליווי</span></div>
              <div class="ticks" data-ticks="0,10,21,31">{ticks}</div>
            </div>
          </div>
          <div class="mcard mcard--white fade-up" style="--d:200ms">
            {picture(p, "service-business", "", "(max-width: 809px) 100vw, 423px", cls="mcard__img", widths=(480, 960))}
            <h3 class="h6">מלווים מגוון לקוחות</h3>
            <div class="marquee" aria-label="{', '.join(marquee_items)}"><div class="marquee__track" aria-hidden="true">{marquee}</div></div>
          </div>
        </div>
      </div>
    </section>

    <section class="about" id="about" aria-labelledby="about-title">
      <div class="container about__inner">
        <div class="about__text">
          <h2 class="h2 split" id="about-title">מומחיות פיננסית שמעבר <span class="text-yellow">למספרים</span></h2>
          <p class="lead fade-up" style="--d:200ms">משרד אלירז הוא משרד רואי חשבון קטן ובוטיקי שמעניק שירות אישי ומקצועי לעוסקים מורשים, עוסקים פטורים, עסקים זעירים, חברות ועמותות.</p>
          <ul class="checks">
            <li class="fade-up" style="--d:250ms">{CHECK}שירות זמין ושקיפות מלאה בכל שלב.</li>
            <li class="fade-up" style="--d:350ms">{CHECK}יחס אישי והבנה מעמיקה של הצרכים הייחודיים של כל לקוח.</li>
            <li class="fade-up" style="--d:450ms">{CHECK}ליווי מקצועי לאורך כל הדרך.</li>
          </ul>
        </div>
        <div class="about__media">
          {picture(p, "hero-photo", "משרד אלירז מיכאל ושות׳", "(max-width: 809px) 100vw, 640px")}
        </div>
      </div>
    </section>
  </div>

  <section class="services" id="services" aria-labelledby="services-title">
    <div class="container">
      <div class="section-head">
        <h2 class="h2 split" id="services-title">כל מה שהעסק שלך צריך</h2>
        <p class="lead fade-up" style="--d:200ms">מענה מדויק לצרכים של העסק שלך, בכל שלב בדרך — מהנהלת החשבונות השוטפת ועד לתכנון המס.</p>
      </div>
      <div class="services__track" style="--tabs:{len(SERVICES)}">
        <div class="services__sticky">
          <div class="tabs" role="tablist" aria-label="השירותים">{tabs}</div>
          <div class="panels">
{nl.join(panels)}
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="industries" aria-labelledby="audience-title">
    <div class="container">
      <div class="section-head">
        <h2 class="h2 split" id="audience-title">למי אנחנו מתאימים</h2>
        <p class="lead fade-up" style="--d:200ms">ליווי חשבונאי, פיננסי ומיסויי לעצמאים, עסקים וחברות — מותאם לשלב ולאופי הפעילות של כל לקוח.</p>
      </div>
      <ul class="ind-grid">{audience}</ul>
    </div>
  </section>

  <section class="why" id="why" aria-labelledby="why-title">
    <div class="container">
      <div class="why__head">
        <h2 class="h2 text-yellow split" id="why-title">למה {FIRM}</h2>
        <p class="lead fade-up" style="--d:200ms">משרד אישי ונגיש, עם הקפדה מקצועית וראייה רחבה — שותף לדרך בכל החלטה פיננסית.</p>
      </div>
      <ul class="why__cards">{"".join(why)}</ul>
    </div>
  </section>

  <section class="faq" id="faq" aria-labelledby="faq-title">
    <div class="container">
      <div class="faq__head">
        <h2 class="h2 split" id="faq-title">שאלות נפוצות</h2>
        <p class="lead fade-up" style="--d:200ms">כל מה שכדאי לדעת לפני שמתחילים לעבוד יחד.</p>
      </div>
      <div class="faq__list">{faq}</div>
    </div>
  </section>

</main>
{footer(p)}"""


def guide_page(g):
    p = "../../"
    others = "".join(
        f"""<a class="guide" href="{p}insights/{o['slug']}/"><span class="tags"><span>ידע מקצועי</span></span><span class="h5">{o['title']}</span><span class="text-grey">{o['excerpt']}</span><span class="more">לקריאה ←</span></a>"""
        for o in GUIDES if o is not g)
    return f"""{head(p, f"{g['title']} | {FIRM_FULL}", g['excerpt'], url=f"{SITE_URL}insights/{g['slug']}/")}
{header(p)}
<main id="main">
  <section class="page-hero">
    <div class="container">
      <p class="tags fade-up"><a href="{p}">דף הבית</a><i></i><span>ידע מקצועי</span></p>
      <h1 class="h2 split">{g['title']}</h1>
    </div>
  </section>
  <article class="article">
    <div class="article__inner">
      <div class="article__image fade-up">{picture(p, g['image'], "", "(max-width: 809px) 100vw, 760px", eager=True)}</div>
      <div class="article__body fade-up">
        <p>{g['p1']}</p>
        <h2 class="h4">{g['h2']}</h2>
        <p>{g['p2']}</p>
        <p class="article__note">המידע כללי בלבד ואינו מחליף ייעוץ מקצועי אישי.</p>
      </div>
      <div class="article__cta fade-up">
        <p class="h5">רוצים לבדוק מה מתאים לעסק שלכם?</p>
        <a class="btn btn--dark" href="{TEL}">יצירת קשר</a>
      </div>
    </div>
  </article>
  <section class="guides">
    <div class="container">
      <h2 class="h3 split">מדריכים נוספים</h2>
      <div class="guides__grid">{others}</div>
    </div>
  </section>
</main>
{footer(p)}"""


# ---------------------------------------------------------------------------
# Year-end 2026 page (linked from the festive bar at the top of the home page)
# Amounts and rates were supplied by the firm for tax year 2026.
# ---------------------------------------------------------------------------
YEAR_END_SLUG = "year-end-2026"
YEAR_END_TITLE = "סוף שנת 2026: מה כדאי לבדוק לפני שהשנה נגמרת"
YEAR_END_DESC = "פנסיה, קרן השתלמות, תזמון הכנסות והוצאות, חובות אבודים, רווחים כלואים ועוד: הבדיקות שכדאי לעשות לפני 31 בדצמבר 2026."


def ye_checks(items):
    return '<ul class="ye-checks">' + "".join(f"<li>{CHECK}<span>{i}</span></li>" for i in items) + "</ul>"


def ye_bullets(items):
    return '<ul class="ye-list">' + "".join(f"<li><span>{i}</span></li>" for i in items) + "</ul>"


def ye_note(title, body):
    return f'<div class="ye-note"><p class="ye-note__title">{title}</p>{body}</div>'


def ye_todo(text):
    return f'<div class="ye-todo"><p class="ye-todo__title">מה כדאי לעשות עכשיו?</p><p>{text}</p></div>'


YEAR_END = [
    {
        "title": "עצמאים: פנסיה וקרן השתלמות",
        "body": f"""
<p>סוף השנה הוא הזמן לבדוק כמה כבר הופקד השנה לפנסיה ולקרן ההשתלמות, וכמה עוד כדאי להשלים לפני 31 בדצמבר. שני המוצרים מעניקים לעצמאים הטבות מס משמעותיות, אבל רק על הפקדות שבוצעו בתוך שנת המס.</p>
<h3 class="h6">הפקדה לפנסיה</h3>
<p>עצמאי שעומד בהגדרת עמית מוטב נהנה משילוב של ניכוי וזיכוי ממס. בשנת 2026 תקרת ההכנסה המזכה עשויה להגיע ל־232,800 ₪ בשנה.</p>
{ye_bullets(["ניכוי מההכנסה החייבת בגין הפקדות של עד 25,608 ₪, בכפוף לתנאים.", "זיכוי ממס בגין הפקדות נוספות של עד 12,804 ₪, בכפוף לתנאים."])}
<p>ההטבה בפועל תלויה בגובה ההכנסה, במעמד העמית ובהפקדות שכבר בוצעו השנה.</p>
<h3 class="h6">קרן השתלמות: שתי תקרות, שתי הטבות</h3>
{ye_bullets(["<strong>עד 13,203 ₪ בשנה</strong> עשויים להיות מוכרים בניכוי ממס הכנסה, עד 4.5% מההכנסה הקובעת ובהתאם להכנסה החייבת. כך ההכנסה החייבת קטנה כבר השנה.", "<strong>עד 20,566 ₪ בשנה</strong> נחשבים הפקדה מוטבת: הרווחים שיצטברו עליה יהיו פטורים ממס בעתיד, בכפוף לתנאי המשיכה."])}
<div class="ye-example"><p class="ye-example__title">דוגמה</p><p>עצמאי במדרגת מס שולית של 35% שהפקיד 13,203 ₪ לקרן השתלמות, וההפקדה הוכרה לו במלואה בניכוי, עשוי לחסוך כ־4,621 ₪ במס הכנסה. זאת עוד לפני הרווחים שהחיסכון יצבור לאורך השנים.</p></div>
{ye_todo("לבקש מרואה החשבון חישוב של ההכנסה החייבת הצפויה לשנת 2026, ולבדוק כמה כדאי להשלים לפנסיה ולקרן ההשתלמות. המטרה אינה להפקיד כמה שיותר, אלא לנצל את ההטבות שמתאימות לכם.")}""",
    },
    {
        "title": "דחיית הכנסות והקדמת הוצאות: לתזמן נכון את סוף השנה",
        "body": f"""
<p>עצמאים שמדווחים על בסיס מזומן משלמים מס על הכנסה בשנה שבה התקבל התשלום, ומקבלים הכרה בהוצאה בשנה שבה היא שולמה. לכן לתזמון שלפני 31 בדצמבר יש השפעה על המס של השנה.</p>
{ye_bullets(["<strong>דחיית הכנסות:</strong> תשלום שיתקבל בינואר ולא בדצמבר יירשם כהכנסה של השנה הבאה. כך אפשר להקטין את ההכנסה החייבת השנה.", "<strong>הקדמת הוצאות שוטפות:</strong> הוצאה עסקית שוטפת שהייתם משלמים בכל מקרה, כמו ציוד משרדי, תחזוקה או שירותים מקצועיים, אפשר לשלם עד סוף דצמבר, ואז היא תוכר כבר השנה."])}
{ye_note("חשוב לדעת", ye_bullets(["הכלל מתאים בעיקר למי שמדווח על בסיס מזומן. חברות ועסקים שמדווחים על בסיס מצטבר פועלים לפי כללים אחרים.", "תשלום מראש על תקופה של השנה הבאה, כמו שכירות או מנוי שנתי, לא בהכרח יוכר כולו כהוצאה השנה.", "דחיית הכנסה לא תמיד משתלמת. אם צפויה הכנסה גבוהה יותר בשנה הבאה, המס עלול להיות גבוה יותר.", "למועד הוצאת החשבונית יש השלכה גם על הדיווח למע״מ. כדאי לתאם אותו מראש.", "התזמון צריך לשקף עסקאות אמיתיות, ולא רק לנסות לשנות תאריכים על הנייר."]))}
{ye_todo("לבדוק עם רואה החשבון את ההכנסה הצפויה לשנת 2026 ולשנת 2027, ולהחליט אילו תקבולים והוצאות כדאי לתזמן לפני סוף השנה ואילו אחריה.")}""",
    },
    {
        "title": "חובות אבודים: לבדוק לפני סוף השנה מה כבר לא ייגבה",
        "body": f"""
<p>לקוח שלא שילם ולא צפוי לשלם הוא לא רק הפסד כספי. בתנאים מסוימים אפשר להכיר בחוב כהוצאה לצורכי מס, ולקבל בחזרה את המע״מ ששולם על העסקה.</p>
{ye_bullets(["<strong>מס הכנסה:</strong> חוב שהתברר כאבוד בשנת המס עשוי להיות מוכר כהוצאה באותה שנה, בתנאי שההכנסה ממנו דווחה בעבר.", "<strong>מע״מ:</strong> מי ששילם מע״מ על חשבונית שלא נפרעה יכול, בתנאים מסוימים ובמסגרת הזמנים הקבועה בחוק, לבקש להקטין את מס העסקאות בגובה המע״מ על החוב."])}
{ye_note("חשוב לדעת", ye_bullets(["ההכרה בחוב אבוד דורשת הוכחה שנעשו מאמצי גבייה סבירים: מכתבי דרישה, פניות, הליכים משפטיים או הליכי חדלות פירעון של הלקוח.", "מי שמדווח על בסיס מזומן ומעולם לא רשם את ההכנסה, לא יכול בדרך כלל לדרוש ניכוי על החוב.", "לבקשת ההחזר במע״מ יש תנאים ולוחות זמנים, ולכן לא כדאי לחכות איתה."]))}
{ye_todo("לעבור על רשימת החובות הפתוחים של הלקוחות, לרכז את התיעוד של מאמצי הגבייה, ולבדוק עם רואה החשבון אילו חובות אפשר להכיר כאבודים כבר השנה.")}""",
    },
    {
        "title": "רווחים כלואים: לבדוק את יחס הרווח למחזור",
        "body": f"""
<p>בעלי שליטה בחברות מעטים צריכים לבדוק לפני סוף השנה את הרווח של החברה ביחס למחזור. לפי החוק החדש בנושא &quot;רווחים כלואים&quot;, חברה שהרווח שלה גבוה מ־25% מהמחזור עלולה להיות חייבת במס נוסף על רווחים שלא חולקו.</p>
{ye_bullets(["<strong>הגדלת שכר בעל החברה:</strong> אחת הדרכים להוריד את הרווח אל מתחת ל־25% מהמחזור היא להגדיל את השכר שהחברה משלמת לבעל השליטה. השכר מוכר לחברה כהוצאה, ולכן הוא מקטין את הרווח.", "<strong>חלוקת דיבידנד:</strong> חלופה נוספת היא לחלק רווחים שנצברו, השנה או בשנה הבאה, לפי שיעורי המס הרלוונטיים.", "<strong>לבחון את התמונה המלאה:</strong> שכר גבוה יותר מגדיל את מס ההכנסה ואת דמי הביטוח הלאומי של בעל השליטה. לכן צריך להשוות בין העלות של כל חלופה לבין המס שהיא חוסכת."])}
{ye_note("חשוב לדעת", ye_bullets(["הגדלת השכר צריכה להיות מבוצעת ומדווחת עד סוף שנת המס, ולהיות סבירה ביחס לעבודה שבעל השליטה עושה בחברה.", "חלוקת דיבידנד מחייבת עמידה במבחני החלוקה של חוק החברות, וניכוי מס במקור."]))}
{ye_todo("לבקש מרואה החשבון לחשב את הרווח הצפוי לשנת 2026 ביחס למחזור, ולבדוק אם כדאי להגדיל את השכר או לחלק דיבידנד לפני 31 בדצמבר.")}""",
    },
    {
        "title": "שכירים: לנצל את הטבות המס בפנסיה",
        "body": f"""
<p>הבדיקה מתחילה בתלוש השכר. רבים בודקים רק את הסכום שנכנס לחשבון הבנק, ולא שמים לב מה קורה עם הכסף שמיועד לפנסיה.</p>
{ye_bullets(["האם המעסיק מפקיד לפנסיה על כל רכיבי השכר הרלוונטיים?", "האם יש בונוסים, עמלות או תוספות שכר שלא בוצעו בגינם הפקדות?", "אם כן, כדאי לבחון הגדלה של השכר המבוטח או הפקדות עצמאיות."])}
<h3 class="h6">חלק העובד בהפקדה</h3>
<p>כדאי לבדוק אם להגדיל את הפקדת העובד לפנסיה עד 7% מהשכר המבוטח. בשנת 2026 תקרת ההכנסה החודשית המזכה בזיכוי מס לשכיר היא 9,700 ₪. הפקדה מזכה של עד 679 ₪ בחודש עשויה להקנות זיכוי מס של 35%, כלומר עד כ־238 ₪ בחודש, בכפוף לתנאים. וזאת בנוסף להגדלת החיסכון לפנסיה עצמו.</p>
<h3 class="h6">בעלי שכר גבוה</h3>
<p>אפשר לבחון גם הגדלה של החיסכון מעבר לתקרות הטבת המס, ובפרט הפקדות שעשויות להיחשב בעתיד ככספי קצבה מוכרת. לא כל הפקדה נוספת מזכה בהטבת מס מיידית, אבל חלק מההפקדות עשויות להעניק יתרון במיסוי בעת קבלת הקצבה.</p>
{ye_todo("לעבור על תלוש השכר: שיעורי ההפקדות, השכר המבוטח ורכיבי שכר שלא בוצעו בגינם הפקדות.")}""",
    },
    {
        "title": "קופת גמל להשקעה: לנצל את תקרת ההפקדה לשנת 2026",
        "body": f"""
<p>קופת גמל להשקעה מתאימה למי שרוצה להשקיע לטווח בינוני או ארוך, בלי לוותר על האפשרות למשוך את הכסף בעת הצורך.</p>
{ye_checks(["הכסף נזיל וניתן למשיכה בכל עת.", "אפשר לעבור בין מסלולי השקעה ובין חברות מנהלות בלי אירוע מס.", "במשיכה חד־פעמית משלמים בדרך כלל 25% מס על הרווח הריאלי בלבד.", "מגיל 60 אפשר להעביר את הכספים לקופה משלמת לקצבה ולקבל קצבה חודשית פטורה ממס, בכפוף לתנאים."])}
<h3 class="h6">כמה אפשר להפקיד בשנת 2026?</h3>
<p>עד 83,641 ₪ לכל אדם, במצטבר בכל קופות הגמל להשקעה הרשומות על שמו.</p>
<h3 class="h6">ומה אם יש יותר כסף פנוי?</h3>
{ye_bullets(["לנצל את התקרה השנה, ולהפקיד סכום נוסף בינואר 2027 לפי התקרה שתיקבע לשנה החדשה.", "לבחון חיסכון נפרד לילדים או לנכדים, כשהמטרה היא באמת לחסוך עבורם והכספים נרשמים על שמם."])}
{ye_note("חשוב לדעת", "<p>ההפקדה עצמה אינה מעניקה הטבה מיידית במס הכנסה. היתרון הוא דחיית המס על הרווחים, והאפשרות לקבל בעתיד קצבה פטורה ממס.</p>")}
{ye_todo("לבדוק כמה כבר הופקד השנה, כמה נותר עד התקרה, והאם מסלול ההשקעה מתאים למטרות.")}""",
    },
    {
        "title": "מגיל 60: מס מופחת על רווחי הון",
        "body": f"""
<p>על רווחים מתיק ניירות ערך משלמים בדרך כלל 25% מס. אבל מגיל 60, כשסך ההכנסה החייבת נמוך מספיק, אפשר במקרים המתאימים ליהנות ממדרגות מס מופחתות גם על רווחי הון ועל הכנסות מריבית.</p>
<h3 class="h6">מדרגות המס המופחתות לשנת 2026</h3>
<table class="ye-table">
  <thead><tr><th>הכנסה חייבת שנתית מצטברת</th><th>שיעור המס</th></tr></thead>
  <tbody>
    <tr><td>עד 84,120 ₪</td><td>10%</td></tr>
    <tr><td>מ־84,121 ₪ עד 120,720 ₪</td><td>14%</td></tr>
    <tr><td>מ־120,721 ₪ עד 228,000 ₪</td><td>20%</td></tr>
  </tbody>
</table>
<p>מעל המדרגות האלה חלים שיעורי המס הרגילים לפי סוג ההכנסה. המדרגות מתייחסות לכלל ההכנסה החייבת, ולא רק לרווחים מההשקעות.</p>
<div class="ye-example"><p class="ye-example__title">דוגמה</p><p>גמלאי בן 70 שהכנסתו החייבת השנתית, אחרי הפטורים והניכויים, היא 90,000 ₪, מימש רווח הון חייב במס של 20,000 ₪. במקרה רגיל, מס של 25% על הרווח הוא 5,000 ₪. מאחר שמלאו לו 60, ובהנחה שכל הרווח נכנס למדרגת המס של 14%, המס על הרווח עשוי להסתכם ב־2,800 ₪ בלבד: חיסכון אפשרי של 2,200 ₪. הדוגמה מניחה שאין הכנסות נוספות או נסיבות שמשנות את חישוב המס.</p></div>
<p>הבנק או בית ההשקעות לא בהכרח מחשבים את ההטבה הזו מעצמם. ייתכן שנוכה מס גבוה מדי, ואפשר לבקש החזר.</p>
<h3 class="h6">איך בודקים?</h3>
<ol class="ye-steps"><li>מוציאים טופס 867 מהבנק או מבית ההשקעות.</li><li>מרכזים את אישורי ההכנסות השנתיים, כולל שכר וקצבאות חייבות.</li><li>בודקים את סך ההכנסה החייבת אחרי הפטורים והניכויים.</li><li>בוחנים אם אפשר להגיש בקשה להחזר מס.</li></ol>""",
    },
    {
        "title": "גמלאים: השקעה לפי תיקון 190",
        "body": f"""
<p>כשבודקים חסכונות בגיל הפרישה, כדאי להסתכל לא רק על התשואה, אלא גם על המס, על הנזילות ועל ההתאמה לצרכים. אחת האפשרויות היא השקעה בקופת גמל לפי תיקון 190.</p>
<h3 class="h6">למי זה יכול להתאים?</h3>
<p>בין היתר, למי שמלאו לו 60, מקבל קצבה חודשית מזערית כנדרש, ויש לו כספים פנויים להשקעה. בשנת 2026 סכום הקצבה המזערית לצורך משיכה הונית במסלול הרלוונטי הוא 5,306 ₪ בחודש.</p>
<h3 class="h6">היתרונות האפשריים</h3>
{ye_checks(["דחיית המס על הרווחים כל עוד הכספים נשארים בקופה.", "מעבר בין מסלולי השקעה בלי אירוע מס.", "משיכה הונית של כספים מתאימים במס של 15% על הרווח הנומינלי, בכפוף לתנאים.", "אפשרות לקבל קצבה מוכרת פטורה ממס.", "יתרונות אפשריים בתכנון הורשה ובהעברה בין־דורית."])}
{ye_note("חשוב לדעת", ye_bullets(["בשנת 2026 הרובד הראשון של ההפקדה הוא 38,412 ₪. כספים אלה מסווגים ככלל ככספי קצבה מזכה, וחלים עליהם כללי משיכה ומיסוי נפרדים. לכן לא כל סכום שמפקידים לפי תיקון 190 ניתן למשוך מיד במס של 15%.", "מס של 15% על רווח נומינלי אינו תמיד נמוך יותר, מבחינה כלכלית, ממס של 25% על רווח ריאלי."]))}
{ye_todo("לבדוק איזו קצבה מתקבלת, כמה כסף צריך להישאר נזיל, מה טווח ההשקעה ומה המשמעות של כל חלופה. בגיל הפרישה, השקעה טובה היא כזו שמתאימה לצרכים ולתוכניות, ולא רק כזו שמייצרת תשואה.")}""",
    },
]


def year_end_page():
    p = "../"
    sections = "".join(
        f"""
      <section class="ye-section fade-up" aria-labelledby="ye-{k + 1}">
        <p class="ye-section__num" aria-hidden="true">{k + 1:02d}</p>
        <h2 class="h4" id="ye-{k + 1}">{s['title']}</h2>
        <div class="ye-section__body">{s['body']}
        </div>
      </section>"""
        for k, s in enumerate(YEAR_END))
    return f"""{head(p, f"{YEAR_END_TITLE} | {FIRM_FULL}", YEAR_END_DESC, url=f"{SITE_URL}{YEAR_END_SLUG}/")}
{header(p)}
<main id="main">
  <section class="page-hero">
    <div class="container">
      <p class="tags fade-up"><span>סוף שנה 2026</span><i></i><span>ידע מקצועי</span></p>
      <h1 class="h2 split">{YEAR_END_TITLE}</h1>
      <p class="page-hero__lead fade-up" style="--d:300ms">כמה בדיקות לפני 31 בדצמבר יכולות לחסוך מס, להגדיל את החיסכון ולהיערך נכון לשנה הבאה. ריכזנו את הנושאים החשובים לעצמאים, לבעלי חברות, לשכירים ולגמלאים.</p>
    </div>
  </section>
  <article class="article ye">
    <div class="article__inner">{sections}
      <p class="article__note fade-up">המידע כללי בלבד ואינו מחליף ייעוץ מקצועי אישי. הסכומים והשיעורים מתייחסים לשנת המס 2026, וההטבות כפופות לתנאים הקבועים בחוק.</p>
      <div class="article__cta fade-up">
        <p class="h5">רוצים לבדוק מה מתאים לכם לפני סוף השנה?</p>
        <a class="btn btn--dark" href="{TEL}">יצירת קשר</a>
      </div>
    </div>
  </article>
</main>
{footer(p)}"""


def not_found():
    p = "/"
    return f"""{head(p, f"הדף לא נמצא | {FIRM_FULL}", DESC)}
<main id="main" class="notfound">
  <div>
    <p class="h1">404</p>
    <p class="lead">הדף שחיפשתם לא נמצא.</p>
    <a class="btn" href="{p}">חזרה לדף הבית</a>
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
write(f"{YEAR_END_SLUG}/index.html", year_end_page())
write("404.html", not_found())
