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


CHECK = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8.5l3.2 3L13 4.5"/></svg>'
ARROW_R = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3l5 5-5 5"/></svg>'
ARROW_L = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 3L5 8l5 5"/></svg>'

NAV = [("#services", "השירותים"), ("#about", "אודות"), ("#why", "למה אנחנו"), ("#faq", "שאלות נפוצות")]


def logo(p, cls="brand__logo"):
    return f'<picture><source srcset="{p}assets/img/logo.webp" type="image/webp"><img class="{cls}" src="{p}assets/img/logo.png" alt="" width="165" height="144"></picture>'


def header(p, home):
    h = "" if home else p
    links = "".join(f'<a href="{h}{href}">{label}</a>' for href, label in NAV)
    return f"""
<header class="site-header">
  <div class="container site-header__inner">
    <a class="brand" href="{p}" aria-label="{FIRM_FULL} — דף הבית">{logo(p)}<span class="brand__name">{FIRM}</span></a>
    <nav class="nav" aria-label="ניווט ראשי">{links}</nav>
    <a class="btn" href="{h}#contact">יצירת קשר</a>
    <button class="menu-toggle" type="button" aria-label="תפריט" aria-expanded="false"><span></span><span></span><span></span></button>
  </div>
</header>
<nav class="mobile-menu" aria-label="ניווט נייד">{links}<a class="btn" href="{h}#contact">יצירת קשר</a></nav>"""


def footer(p, home):
    h = "" if home else p
    guides = "".join(f'<li><a href="{p}insights/{g["slug"]}/">{g["title"]}</a></li>' for g in GUIDES)
    nav = "".join(f'<li><a href="{h}{href}">{label}</a></li>' for href, label in NAV)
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
        <a class="brand" href="{p}">{logo(p)}<span class="brand__name">{FIRM}</span></a>
        <p>ראיית חשבון, ייעוץ וליווי פיננסי לעוסקים מורשים, פטורים זעירים, חברות ועמותות.</p>
      </div>
      <div class="footer-col"><h3>ניווט</h3><ul>{nav}</ul></div>
      <div class="footer-col"><h3>ידע מקצועי</h3><ul>{guides}</ul></div>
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


SERVICES = [
    {
        "icon": "business", "title": "ליווי עסקים ועצמאיים", "img": "service-business",
        "text": "מהרעיון הראשון, דרך פתיחת התיקים ועד לבניית שגרת עבודה פיננסית נכונה.",
        "bullets": ["פתיחת תיקים ברשויות", "בחירת סוג העוסק המתאים", "ליווי שוטף ותכנון תזרים", "ייעוץ בקבלת החלטות עסקיות"],
        "widget": lambda: status_widget("פתיחת עסק", [("פתיחת תיק במע״מ", "הושלם", True), ("מס הכנסה וביטוח לאומי", "הושלם", True), ("שגרת דיווח חודשית", "פעיל", False)]),
    },
    {
        "icon": "tax", "title": "ייעוץ מס", "img": "service-tax",
        "text": "בחינה של האפשרויות העומדות בפניך ותכנון אחראי המותאם לפעילות ולמטרות שלך.",
        "bullets": ["תכנון מס שנתי", "בחינת הטבות וזיכויים", "מענה לפניות רשויות המס", "ליווי בהחלטות עסקיות"],
        "widget": lambda: bars_widget("תכנון מס", "תמונה חודשית", "מעודכן"),
    },
    {
        "icon": "reports", "title": "דוחות שנתיים", "img": "service-reports",
        "text": "הכנה והגשה של דוחות והצהרות, תוך הקפדה על הפרטים ועל התמונה המלאה.",
        "bullets": ["דוחות שנתיים לעצמאים ולחברות", "הצהרות הון", "דוחות כספיים", "עמידה בלוחות הזמנים"],
        "widget": lambda: status_widget("סטטוס דיווחים", [("דוח שנתי", "הוגש", True), ("הצהרת הון", "בהכנה", False), ("דוח כספי", "הושלם", True)]),
    },
    {
        "icon": "bookkeeping", "title": "הנהלת חשבונות", "img": "service-bookkeeping",
        "text": "ניהול שוטף ומסודר של ספרי העסק, מעקב ודיווח לרשויות, כדי שתמיד תהיה לך תמונה ברורה.",
        "bullets": ["רישום והנהלת ספרים", "דיווחי מע״מ ומקדמות", "התאמות בנקים", "שירותי חשבות שכר"],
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
    {"big": "4", "title": "תחומי שירות", "text": "ליווי עסקים ועצמאיים, ייעוץ מס, דוחות שנתיים והנהלת חשבונות — במקום אחד."},
    {"icon": "business", "title": "שירות אישי ומקצועי", "text": "משרד קטן ובוטיקי, עם יחס אישי והבנה מעמיקה של הצרכים הייחודיים של כל לקוח."},
    {"big": "רו״ח", "title": "משרד רואי חשבון", "text": "ראיית חשבון, ייעוץ וליווי פיננסי לעוסקים מורשים, פטורים זעירים, חברות ועמותות."},
    {"icon": "tax", "title": "זמינות ושקיפות", "text": "לא רק כשמגיע מועד הדוח. כתובת מקצועית לאורך כל השנה."},
    {"big": "1:1", "title": "ליווי לאורך כל הדרך", "text": "מכירים אותך בשם, מבינים את הצרכים ומתאימים את הפתרון."},
]

QUOTES = [
    {"img": "hero-photo", "q": "אני מאמין בשירות זמין, שקיפות ויחס אישי, עם דגש על הבנה מעמיקה של הצרכים הייחודיים של כל לקוח וליווי לאורך כל הדרך.",
     "big": "1:1", "sub": "ליווי אישי לאורך כל הדרך"},
    {"img": "service-business", "q": "משרד אישי ונגיש, עם הקפדה מקצועית וראייה רחבה. מההתנהלות השוטפת ועד לתכנון הצעד הבא — יש עם מי להתייעץ.",
     "big": "שקיפות", "sub": "בכל שלב ובכל דיווח"},
    {"img": "service-tax", "q": "באלירז מיכאל ושות׳ אנחנו מאמינים שראיית חשבון טובה מתחילה בהקשבה. אנחנו לומדים את העסק שלך, מבינים את האתגרים ומלווים אותך בקבלת ההחלטות הקטנות והגדולות.",
     "big": "4", "sub": "תחומי שירות תחת קורת גג אחת"},
]

FAQ = [
    ("אילו שירותים המשרד מעניק?",
     "הנהלת חשבונות, שירותי חשבות שכר, דוחות שנתיים והצהרות הון, ייעוץ ותכנון מס, ליווי עצמאים ופתיחת עסקים ושירותים לחברות בע״מ."),
    ("עם מי אתם עובדים?",
     "עם עוסקים מורשים, פטורים זעירים, חברות ועמותות — מעצמאים ויזמים בתחילת הדרך ועד עסקים וחברות פעילים."),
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

    ticks = "".join("<i></i>" for _ in range(32))
    marquee_items = ["עוסקים מורשים", "פטורים זעירים", "חברות בע״מ", "עמותות", "עצמאים", "יזמים", "בעלי מקצועות חופשיים"]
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
            {s['widget']()}
          </div>
        </article>""")

    audience = "".join(f"""<li class="ind-card rise" style="--i:{k}"><h3 class="h6">{t}</h3><div class="ind-card__img">{picture(p, img, '', '(max-width: 809px) 50vw, 232px', widths=(480, 960) if img.startswith('service') else (960, 1600))}</div></li>""" for k, (t, img) in enumerate(AUDIENCE))

    why = []
    for k, w in enumerate(WHY):
        top = f'<p class="h3">{w["big"]}</p>' if "big" in w else f'<span class="icon icon--{w["icon"]} why-card__icon"></span>'
        why.append(f"""<li class="why-card" style="--k:{2 - k}">{top}<h3 class="h5">{w['title']}</h3><p>{w['text']}</p></li>""")

    quotes = "".join(f"""<figure class="quote">
          {picture(p, q['img'], '', '240px', widths=(480, 960) if q['img'].startswith('service') else (960, 1600))}
          <div class="quote__body"><blockquote>״{q['q']}״</blockquote><figcaption><cite>{FIRM}<span>משרד רואי חשבון</span></cite></figcaption></div>
          <span class="quote__rule" aria-hidden="true"></span>
          <div class="quote__stat"><p class="h3">{q['big']}</p><p>{q['sub']}</p></div>
        </figure>""" for q in QUOTES)

    faq = "".join(f"""<div class="faq__item fade-up" style="--d:{k * 70}ms">
          <button class="faq__q" type="button" aria-expanded="false">{q}<i aria-hidden="true"></i></button>
          <div class="faq__a"><div><p>{a}</p></div></div>
        </div>""" for k, (q, a) in enumerate(FAQ))

    nl = "\n"
    return f"""{head(p, FIRM_FULL, DESC)}
{header(p, True)}
<main id="main">

  <section class="hero" aria-label="{FIRM}">
    <div class="hero__media">
      {media}
    </div>
    <div class="container hero__inner">
      <div class="hero__content">
        <p class="tags fade-up"><span>ראיית חשבון</span><i></i><span>ייעוץ מס</span><i></i><span>ליווי פיננסי</span></p>
        <h1 class="h1 hero__title split" style="--d:100ms"><span>{FIRM}</span> <span>משרד רואי חשבון</span></h1>
        <p class="hero__lead fade-up" style="--d:500ms">ראיית חשבון, ייעוץ וליווי פיננסי לעוסקים מורשים, פטורים זעירים, חברות ועמותות.</p>
        <div class="hero__actions fade-up" style="--d:650ms"><a class="btn" href="#contact">יצירת קשר</a></div>
      </div>
      <div class="hero__stats fade-up" style="--d:800ms">
        <div class="stat"><strong>4 תחומי שירות</strong><span>עסקים, מס, דוחות והנהלת חשבונות</span></div>
        <div class="stat"><strong>יחס אישי</strong><span>משרד בוטיק בקריית ביאליק</span></div>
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
          <p class="lead fade-up" style="--d:200ms">משרד אלירז הוא משרד רואי חשבון קטן ובוטיקי שמעניק שירות אישי ומקצועי לעוסקים מורשים, פטורים זעירים, חברות ועמותות.</p>
          <ul class="checks">
            <li class="fade-up" style="--d:250ms">{CHECK}שירות זמין ושקיפות מלאה בכל שלב.</li>
            <li class="fade-up" style="--d:350ms">{CHECK}יחס אישי והבנה מעמיקה של הצרכים הייחודיים של כל לקוח.</li>
            <li class="fade-up" style="--d:450ms">{CHECK}ליווי מקצועי לאורך כל הדרך.</li>
          </ul>
        </div>
        <div class="about__media">
          {picture(p, "hero-photo", "משרד אלירז מיכאל ושות׳", "(max-width: 809px) 100vw, 640px")}
          <div class="widget fade-up" style="--d:300ms" aria-hidden="true">
            <div class="widget__head"><span class="h6">תמונה פיננסית ברורה</span><span class="pill">↗ מעודכן</span></div>
            <svg class="spark" viewBox="0 0 340 76" preserveAspectRatio="none"><path d="M4 62 C 40 60, 60 40, 96 46 S 150 64, 186 40 S 250 30, 280 24 S 320 10, 336 6"/></svg>
            <div class="widget__foot"><span>דיווח שוטף</span><strong>בזמן</strong></div>
          </div>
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

  <section class="quotes" aria-labelledby="quotes-title">
    <div class="container">
      <div class="quotes__head">
        <div><h2 class="h2 split" id="quotes-title">שותפות אמיתית</h2><p class="h2 split" style="--d:150ms">תוצאות לאורך זמן</p></div>
        <p class="fade-up">כך אנחנו רואים את העבודה עם כל לקוח — מההתנהלות השוטפת ועד לתכנון הצעד הבא.</p>
      </div>
      <div class="carousel fade-up"><div class="carousel__track">{quotes}</div></div>
      <div class="carousel__nav"><button type="button" data-prev aria-label="הקודם">{ARROW_R}</button><button type="button" data-next aria-label="הבא">{ARROW_L}</button></div>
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
{footer(p, True)}"""


def guide_page(g):
    p = "../../"
    others = "".join(
        f"""<a class="guide" href="{p}insights/{o['slug']}/"><span class="tags"><span>ידע מקצועי</span></span><span class="h5">{o['title']}</span><span class="text-grey">{o['excerpt']}</span><span class="more">לקריאה ←</span></a>"""
        for o in GUIDES if o is not g)
    return f"""{head(p, f"{g['title']} | {FIRM_FULL}", g['excerpt'])}
{header(p, False)}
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
        <a class="btn btn--dark" href="{p}#contact">יצירת קשר</a>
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
{footer(p, False)}"""


def not_found():
    p = "/mikieliraz/"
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
write("404.html", not_found())
