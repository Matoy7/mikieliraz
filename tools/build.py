#!/usr/bin/env python3
"""Generates the site's HTML pages from one template so the header, footer and
head stay identical everywhere. Run:  python3 tools/build.py
Edit content here, not in the generated .html files."""
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent

FIRM = "אלירז ושות׳ רואי חשבון"
FIRM_FULL = FIRM
SITE_URL = "https://eliraz.co.il/"  # canonical address; share previews need absolute URLs
EMAIL = "office@eliraz.co.il"
PHONE = "04-8732323"
ADDRESS = "דרך עכו 80, קריית ביאליק"
WAZE = f"https://waze.com/ul?q={quote(ADDRESS, safe='')}&navigate=yes"
TEL = "tel:" + PHONE.replace("-", "")
WHATSAPP = "https://wa.me/972505204016"  # the office mobile, 050-520-4016
WA_BTN = (f'<a class="wa-btn" href="{WHATSAPP}" target="_blank" rel="noopener" aria-label="שליחת הודעה בוואטסאפ">'
          '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.25-.46-2.38-1.47-.88-.79-1.47-1.76-1.65-2.06-.17-.3-.02-.46.13-.61.14-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.08c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.69.63.71.23 1.36.2 1.87.12.57-.08 1.76-.72 2.01-1.42.25-.7.25-1.29.17-1.42-.07-.12-.27-.2-.57-.35zM12.04 21.5h-.01a9.45 9.45 0 0 1-4.82-1.32l-.35-.21-3.58.94.96-3.49-.23-.36a9.43 9.43 0 0 1-1.45-5.03c0-5.22 4.25-9.47 9.48-9.47 2.53 0 4.91.99 6.7 2.78a9.4 9.4 0 0 1 2.77 6.7c0 5.22-4.25 9.46-9.47 9.46zm8.06-17.53A11.33 11.33 0 0 0 12.04.63C5.76.63.65 5.74.65 12.02c0 2.01.52 3.96 1.52 5.69L.55 23.6l6.04-1.58a11.36 11.36 0 0 0 5.44 1.39h.01c6.28 0 11.39-5.11 11.39-11.39 0-3.04-1.18-5.9-3.33-8.05z"/></svg></a>')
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


# Cloudflare Web Analytics (page views, cookie-free). The token is public by design.
ANALYTICS = ("<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
             "data-cf-beacon='{\"token\": \"dbd30d0753764b4cacac3b2971748e26\"}'></script><!-- End Cloudflare Web Analytics -->")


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
  <meta name="google-site-verification" content="j_ru1DxMHJ20bXu9ieBSSu3coXs1A4H1btOGtjlzjT0" />
  <meta name="theme-color" content="#0a1c30">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="he_IL">
  <meta property="og:site_name" content="{FIRM_FULL}">
  <meta property="og:url" content="{url or SITE_URL}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="{SITE_URL}og-image.jpg?v=3">
  <meta property="og:image:secure_url" content="{SITE_URL}og-image.jpg?v=3">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{FIRM_FULL}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{SITE_URL}og-image.jpg?v=3">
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


def back_top(p):
    return f'<a class="page-hero__back fade-up" href="{p}"><span aria-hidden="true">→</span> חזרה לדף הראשי</a>'


def header(p):
    return f"""
<header class="site-header">
  <div class="container site-header__inner">
    <a class="brand" href="{p or '#'}" aria-label="{FIRM} – לדף הראשי">{logo(p)}<span class="brand__name">{FIRM}</span></a>
    <span class="contact-pair"><a class="btn header-call" href="{TEL}" aria-label="יצירת קשר בטלפון"><span class="header-call__txt">יצירת קשר</span><svg class="header-call__ico" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1L6.6 10.8z"/></svg></a>{WA_BTN}</span>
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
{ANALYTICS}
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


OAP_SLUG = "old-age-pension"  # old-age pension guide, listed on the special-topics page
CAR_SLUG = "car-benefit"  # company-car benefit guide, listed on the special-topics page
OSEK_SLUG = "osek-patur-2026"  # the exempt-dealer guide, linked from "עוסק פטור" in the hero list
REFUND_SLUG = "tax-refund"  # tax-refund guide, linked from the hero tools panel
ESEK_SLUG = "esek-zair"  # small-business (עסק זעיר) guide, linked from "עסק זעיר" in the hero list
CALC_SLUG = "salary-calculator"  # net-salary calculator, listed on the special-topics page
TOPICS_SLUG = "topics"  # topics index page, linked from "סוגיות שונות" in the hero tools panel
RENT_SLUG = "rental-income-tax"  # rental-income tax guide, listed on the special-topics page

HERO_LIST = [
    "ראיית חשבון", "חברות", "עצמאים", "עוסק פטור", "עסק זעיר", "עמותות", "הנהלת חשבונות",
    "משכורות", "החזרי מס", "דוחות לרשויות", "ייעוץ וליווי פיננסי", "ליווי בהשגת הלוואות", "ייצוג מול רשויות המס", "בדיקת שומות מס שבח", "מיסוי בינלאומי", "מס ערך מוסף",
    "ביטוח לאומי",
]

# "כלים לשימושך" — visitor tools panel in the hero, kept apart from the firm's services list.
TOOL_ICONS = {
    "calc": '<rect x="5" y="2.5" width="14" height="19" rx="2"/><rect x="8" y="5.5" width="8" height="4" rx="1"/><path d="M8.5 13h.01M12 13h.01M15.5 13h.01M8.5 16.5h.01M12 16.5h.01M15.5 16.5h.01"/>',
    "refund": '<path d="M3 12a9 9 0 1 0 3-6.7"/><path d="M3 4v5h5"/><path d="M12 7.5v9M14.5 9.5c-.5-.8-1.4-1.2-2.5-1.2-1.4 0-2.5.8-2.5 1.9s1 1.6 2.5 1.9 2.5.8 2.5 1.9-1.1 1.9-2.5 1.9c-1.1 0-2-.4-2.5-1.2"/>',
    "grid": '<rect x="3.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.5"/>',
    "tool": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3.5 17.5a1.4 1.4 0 0 0 2 2l5.8-5.8a4 4 0 0 0 5.4-5.4l-2.4 2.4-2-2z"/>',
    "list": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8.5l1.5 1.5 3-3M8 15l1.5 1.5 3-3M15 9h1.5M15 15.5h1.5"/>',
}


def tool_svg(key, size=18):
    return (f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{TOOL_ICONS[key]}</svg>')


TOOLS = [
    ("calc", "מחשבון שכר", "כמה נשאר לי נטו?", f"{CALC_SLUG}/"),
    ("refund", "האם מגיע לי החזר מס?", "בדיקה מהירה של הזכאות", f"{REFUND_SLUG}/"),
    ("grid", "סוגיות שונות", "שווי רכב, דמי שכירות, אזרח ותיק ועוד", f"{TOPICS_SLUG}/"),
    ("list", "הרשימה שלי לסוף השנה", "מסמנים מה רלוונטי ומורידים PDF", "year-end-2026/"),
]
HERO_LIST[HERO_LIST.index("עוסק פטור")] = ("עוסק פטור", f"{OSEK_SLUG}/")
HERO_LIST[HERO_LIST.index("עסק זעיר")] = ("עסק זעיר", f"{ESEK_SLUG}/")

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
    {
        "icon": "nii", "title": "ביטוח לאומי", "img": "about-office", "widths": (960, 1600),
        "text": "טיפול ובדיקת נושאים בביטוח לאומי: בדיקת זכאות, חישוב הקצבה ותכנון נכון לקראת גיל הפרישה.",
        "bullets": ["קצבת אזרח ותיק (זקנה)", "מבחן הכנסות וקצבה חלקית", "תוספת דחייה וויתור על קצבה", "דמי ביטוח לאומי ובריאות"],
        "link": (f"{OAP_SLUG}/", "קצבת אזרח ותיק: המדריך המלא"),
        "widget": None,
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
    {"title": "תחומי שירות", "text": "ליווי עסקים ועצמאיים, ייעוץ מס, דוחות שנתיים, הנהלת חשבונות וביטוח לאומי — במקום אחד."},
    {"icon": "business", "title": "שירות אישי ומקצועי", "text": "משרד בוטיק שמעניק לכל לקוח יחס אישי, תשומת לב מלאה והבנה מעמיקה של הצרכים הייחודיים שלו."},
    {"title": "משרד רואי חשבון", "text": DESC},
    {"icon": "tax", "title": "זמינות ושקיפות", "text": "לא רק כשמגיע מועד הדוח. כתובת מקצועית לאורך כל השנה."},
    {"title": "ליווי לאורך כל הדרך", "text": "מכירים אותך בשם, מבינים את הצרכים ומתאימים את הפתרון."},
    {"icon": "tech", "title": "שימוש בטכנולוגיות מהשורה הראשונה בתחום", "text": "תוכנות מתקדמות, עבודה דיגיטלית ובענן ודיווח מקוון לרשויות, לחיסכון בזמן ובניירת."},
]

FAQ = [
    ("אילו שירותים המשרד מעניק?",
     "הנהלת חשבונות, שירותי חשבות שכר, דוחות שנתיים והצהרות הון, ייעוץ ותכנון מס, מיסוי בינלאומי, מס ערך מוסף, ליווי עצמאים, עוסקים פטורים ועסקים זעירים, פתיחת עסקים, שירותים לחברות בע״מ וביטוח לאומי."),
    ("עם מי אתם עובדים?",
     "עם עוסקים מורשים, עוסקים פטורים ועסקים זעירים, חברות ועמותות — מעצמאים ויזמים בתחילת הדרך ועד עסקים וחברות פעילים."),
    ("מה ההבדל בין עוסק פטור לעוסק מורשה?",
     "עוסק פטור ועוסק מורשה הם סיווגים לצורכי מע״מ. הפטור מתייחס לגביית מע״מ בלבד, ולא לפטור ממס הכנסה או מביטוח לאומי. התאמת הסיווג תלויה בין היתר בתחום העיסוק ובמחזור הפעילות."),
    ("מה זו הצהרת הון ואיך מתכוננים אליה?",
     "הצהרת הון מציגה תמונת מצב של הנכסים וההתחייבויות למועד מסוים, בהתאם לדרישת רשות המסים. ריכוז אישורי בנקים, מסמכי רכוש, הלוואות והשקעות מסייע לבנות תמונה מלאה."),
    ("איך מתחילים לעבוד יחד?",
     "בשיחת היכרות: לומדים להכיר את העסק, הפעילות והצרכים הפיננסיים, מתאימים את השירות הנדרש — ומשם ממשיכים בליווי שוטף לאורך זמן."),
]


# "Founded 1986" seal shown next to the experience line in the hero
SEAL = ('<svg class="seal" viewBox="0 0 120 120" role="img" aria-label="נוסד 1986 · 40 שנות ניסיון">'
        '<circle cx="60" cy="60" r="57" fill="none" stroke="currentColor" stroke-width="1.5"/>'
        '<circle cx="60" cy="60" r="50" fill="none" stroke="currentColor" stroke-width=".8" stroke-dasharray="1.5 3.2"/>'
        '<path d="M30 82c-9-10-11-28-3-41M90 82c9-10 11-28 3-41" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round"/>'
        '<text x="60" y="44" text-anchor="middle" font-size="12" font-weight="600">נוסד</text>'
        '<text class="seal__year" x="60" y="70" text-anchor="middle" font-size="26">1986</text>'
        '<text x="60" y="88" text-anchor="middle" font-size="10" fill-opacity=".85">40 שנות ניסיון</text></svg>')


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

    tools_list = "".join(f'<li><a href="{u}"><span class="tools-panel__ico">{tool_svg(k)}</span>'
                         f'<span class="tools-panel__txt"><b>{t}</b><small>{d}</small></span><span class="tools-panel__arrow" aria-hidden="true">←</span></a></li>'
                         for k, t, d, u in TOOLS)
    hero_list = "".join(f'<li><a class="hero__list-link" href="{t[1]}">{t[0]}</a></li>' if isinstance(t, tuple) else f"<li>{t}</li>" for t in HERO_LIST)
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
            {f'<a class="btn btn--dark panel__link" href="{s["link"][0]}">{s["link"][1]}{ARROW}</a>' if s.get("link") else ''}
          </div>
          <div class="panel__media">
            {picture(p, s['img'], '', '(max-width: 809px) 100vw, 530px', widths=s.get('widths', (480, 960)))}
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
    <div class="hero__media">
      {media}
    </div>
    <div class="container hero__inner">
      <div class="hero__content">
        <p class="tags fade-up"><span>ראיית חשבון</span><i></i><span>ייעוץ מס</span><i></i><span>ליווי פיננסי</span></p>
        <h1 class="h1 hero__title split" style="--d:100ms">{FIRM}</h1>
        <p class="hero__exp fade-up" style="--d:400ms"><span>משרד רואה חשבון עם 40 שנות ניסיון</span>{SEAL}</p>
        <ul class="hero__list fade-up" style="--d:500ms">{hero_list}</ul>
        <aside class="tools-panel fade-up" style="--d:600ms" aria-label="כלים לשימושך">
          <p class="tools-panel__title"><span class="ico">{tool_svg("tool", 16)}</span>כלים לשימושך</p>
          <ul>{tools_list}</ul>
        </aside>
        <div class="hero__actions">
          <span class="contact-pair fade-up" style="--d:650ms"><a class="btn" href="{TEL}">יצירת קשר</a>{WA_BTN}</span>
          <a class="ye-chip fade-up" style="--d:650ms" href="{YEAR_END_SLUG}/">
            <span class="ye-chip__tag">{ICONS["bulb"]}טיפים לחיסכון במס</span>
            <span class="ye-chip__text"><span class="ye-chip__top"><span class="ye-chip__pill">חדש</span>סוף שנת 2026</span><span class="ye-chip__main">המלצות סוף שנה</span></span>
            {ARROW}
          </a>
        </div>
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
          <p class="lead fade-up" style="--d:200ms">משרד אלירז הוא משרד רואי חשבון בוטיק עם 40 שנות ניסיון, שמעניק שירות אישי ומקצועי ברמה הגבוהה ביותר לעוסקים מורשים, עוסקים פטורים, עסקים זעירים, חברות ועמותות.</p>
          <ul class="checks">
            <li class="fade-up" style="--d:250ms">{CHECK}שירות זמין ושקיפות מלאה בכל שלב.</li>
            <li class="fade-up" style="--d:350ms">{CHECK}יחס אישי והבנה מעמיקה של הצרכים הייחודיים של כל לקוח.</li>
            <li class="fade-up" style="--d:450ms">{CHECK}ליווי מקצועי לאורך כל הדרך.</li>
          </ul>
        </div>
        <div class="about__media">
          {picture(p, "hero-photo", "משרד " + FIRM, "(max-width: 809px) 100vw, 640px")}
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
      {back_top(p)}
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
        <div class="article__cta-actions"><a class="btn btn--outline" href="{p}">חזרה לדף הראשי</a><a class="btn btn--dark" href="{TEL}">יצירת קשר</a>{WA_BTN}</div>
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
YEAR_END_PUBLISHED, YEAR_END_UPDATED = "2026-12-10", "2026-12-14"  # bump UPDATED when the topics change
YEAR_END_PDF = "assets/files/year-end-2026.pdf"  # made by tools/make-year-end-pdf.js from tools/print/year-end-2026.html
YEAR_END_DESC = "פנסיה, קרן השתלמות, תזמון הכנסות והוצאות, ספירת מלאי, רכישת רכב, חובות אבודים, רווחים כלואים ועוד: הבדיקות שכדאי לעשות לפני 31 בדצמבר 2026."


def ye_checks(items):
    return '<ul class="ye-checks">' + "".join(f"<li>{CHECK}<span>{i}</span></li>" for i in items) + "</ul>"


def ye_bullets(items):
    return '<ul class="ye-list">' + "".join(f"<li><span>{i}</span></li>" for i in items) + "</ul>"


# Line icons in a yellow circle, used in note and summary titles (same style as the site's other icons)
_ICO = '<span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{}</svg></span>'
ICONS = {
    "bulb": _ICO.format('<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.6 10.8c.7.5 1.1 1.3 1.1 2.1V16h5v-.1c0-.8.4-1.6 1.1-2.1A6 6 0 0 0 12 3z"/>'),
    "alert": _ICO.format('<path d="M10.3 4.2 2.6 17.6A2 2 0 0 0 4.3 20.6h15.4a2 2 0 0 0 1.7-3L13.7 4.2a2 2 0 0 0-3.4 0z"/><path d="M12 9.5v4"/><path d="M12 17h.01"/>'),
    "sparkle": _ICO.format('<path d="M12 3.5l1.9 5.1 5.1 1.9-5.1 1.9L12 17.5l-1.9-5.1L5 10.5l5.1-1.9z"/><path d="M18.5 16v4M16.5 18h4"/>'),
}


def ye_note(title, body, icon="bulb"):
    mark = ICONS[icon] if icon else ""
    return f'<div class="ye-note"><p class="ye-note__title">{mark}{title}</p>{body}</div>'


def ye_todo(text):
    return f'<div class="ye-todo"><p class="ye-todo__title">מה כדאי לעשות עכשיו?</p><p>{text}</p></div>'


def ye_todo_t(title, text):
    return f'<div class="ye-todo"><p class="ye-todo__title">{title}</p><p>{text}</p></div>'


def tbl(head, rows, cls=""):
    th = "".join(f"<th>{h}</th>" for h in head)
    # keep amounts like "עד 3,676 ₪" together on narrow screens
    nb = lambda c: re.sub(r"(?<=\d) ₪", "\u00a0₪", re.sub(r"(^|\s)(עד|מ־|מעל) (?=\d)", lambda m: m.group(1) + m.group(2) + "\u00a0", str(c)))
    trs = "".join("<tr>" + "".join(f"<td>{nb(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="ye-table-wrap"><table class="ye-table{" " + cls if cls else ""}"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'


YEAR_END = [
    {
        "title": "קרן השתלמות: להשלים הפקדות לפני 31 בדצמבר",
        "body": f"""
<p>הרווחים בקרן השתלמות פטורים ממס, ולעצמאים ההפקדה גם מקטינה את ההכנסה החייבת. ההטבות ניתנות רק על כסף שנכנס לקופה בתוך שנת המס, לכן זה הזמן לבדוק כמה כבר הפקדתם השנה.</p>
<h3 class="h6">עצמאים: שתי הטבות נפרדות</h3>
{ye_bullets(["<strong>הטבה עכשיו:</strong> עד 13,203 ₪ יורדים מההכנסה החייבת. זה 4.5% מהכנסה של עד 293,397 ₪. הניכוי מקטין גם את ההכנסה לצורך ביטוח לאומי.", "<strong>הטבה בעתיד:</strong> על הפקדות של עד 20,566 ₪ בשנה, הרווחים שיצטברו פטורים ממס, בכפוף לכללי המשיכה. ככלל, אחרי שש שנות ותק.", "<strong>מעבר לתקרה:</strong> מותר להפקיד יותר, אבל על הסכום הנוסף אין ניכוי, והרווחים עליו חייבים במס."])}
<div class="ye-example"><p class="ye-example__title">דוגמה</p><p>עצמאי במדרגת מס שולית של 35% שהפקיד 13,203 ₪ לקרן השתלמות, וההפקדה הוכרה לו במלואה בניכוי, עשוי לחסוך כ־4,621 ₪ במס הכנסה. זאת עוד לפני הרווחים שהחיסכון יצבור לאורך השנים.</p></div>
<h3 class="h6">שכירים ובעלי שליטה</h3>
{ye_bullets(["המעסיק מפקיד עד 7.5% מהשכר, והעובד עד 2.5%, עד שכר של 188,544 ₪ בשנה.", "<strong>בעל שליטה:</strong> חלק המעסיק עד 4.5% מוכר לחברה כהוצאה. החלק שבין 4.5% ל־7.5% לא מוכר לחברה וצריך לתאם אותו מול מס הכנסה, אבל לבעל השליטה לא נזקף עליו שווי.", "הרווחים על כל ההפקדה, 7.5% מעסיק ועוד 2.5% עובד, פטורים ממס לפי כללי המשיכה."])}
{tbl(["", "תקרת הכנסה שנתית", "שיעור הפקדה", "מוכר בניכוי", "לא מוכר בניכוי", "הפקדה מרבית"], [
    ["<strong>עצמאי</strong>", "293,397 ₪", "7%*", "4.5%", "2.5%", "20,566 ₪"],
    ["<strong>בעל שליטה</strong>, חלק העובד", "188,544 ₪", "2.5%", "–", "–", "4,714 ₪"],
    ["<strong>בעל שליטה</strong>, חלק המעסיק", "188,544 ₪", "7.5%", "4.5%", "3%", "14,141 ₪"],
    ["<strong>שכיר</strong>, חלק העובד", "188,544 ₪", "2.5%", "–", "–", "4,714 ₪"],
    ["<strong>שכיר</strong>, חלק המעסיק", "188,544 ₪", "7.5%", "7.5%", "–", "14,141 ₪"],
], "ye-table--wide")}
<p>* מותר להפקיד יותר, בלי הטבות מס על החלק העודף.</p>
{ye_note("שימו לב למועד", "<p>ההפקדה נחשבת לשנת 2026 רק אם נקלטה בקופה עד 31.12.2026. העבירו אותה בהקדם.</p>", "alert")}
{ye_todo("לבדוק כמה הופקד לקרן ההשתלמות השנה, וכמה נשאר עד התקרה. נעזור לכם לחשב כמה כדאי להשלים.")}""",
    },
    {
        "title": "פנסיה לעצמאים: כמה להפקיד וכמה חוסכים במס",
        "body": f"""
<p>הפקדה לפנסיה היא אחת הדרכים המשתלמות ביותר לעצמאי להקטין את המס, וגם לחסוך לעתיד. קרן פנסיה כוללת לרוב גם ביטוח נכות ואובדן כושר עבודה, לפי תנאי הקרן והמסלול שבחרתם.</p>
<p><strong>הטבות המס:</strong> אפשר ליהנות מהטבות מס על הפקדות של עד 16.5% מההכנסה, ועד 38,412 ₪ בשנה.</p>
{tbl(["חלק ההפקדה", "עד כמה בשנה", "מה מקבלים"], [
    ["עד 11% מההכנסה המזכה", "25,608 ₪", "הסכום יורד מההכנסה החייבת"],
    ["עד 5.5% מההכנסה המזכה", "12,804 ₪", "זיכוי ממס של 35% מההפקדה"],
])}
<div class="ye-example"><p class="ye-example__title">דוגמה: עצמאי עם הכנסה חייבת של 200,000 ₪ בשנה</p>
<p><strong>כמה להפקיד:</strong> 16.5% מ־200,000 ₪ הם 33,000 ₪ בשנה, כ־2,750 ₪ בחודש. מהם 22,000 ₪ (11%) יורדים מההכנסה, ועל 11,000 ₪ (5.5%) מקבלים זיכוי.</p>
{tbl(["", "בלי<br>הפקדה", "עם הפקדה<br>33,000 ₪"], [
    ["הכנסה חייבת", "200,000 ₪", "178,000 ₪"],
    ["מס לפי המדרגות", "29,392 ₪", "24,992 ₪"],
    ["פחות נקודות זיכוי (2.25)", "6,534 ₪", "6,534 ₪"],
    ["פחות זיכוי 35% על 11,000 ₪", "—", "3,850 ₪"],
    ["<strong>מס לתשלום</strong>", "<strong>22,858 ₪</strong>", "<strong>14,608 ₪</strong>"],
], "ye-table--fit")}
<p><strong>החיסכון במס: 8,250 ₪.</strong> רבע מההפקדה חוזר אליכם בהקטנת המס: ההפקדה עולה לכם בפועל כ־24,750 ₪, וכל 33,000 ₪ נצברים לזכותכם בקרן.</p></div>
<p><strong>ומה עם ביטוח לאומי?</strong> ההפקדה לפנסיה לא מקטינה את ההכנסה שעליה משלמים ביטוח לאומי, ודמי הביטוח הלאומי נשארים כמו שהם. בזה היא שונה מקרן השתלמות, שההפקדה אליה כן מקטינה את ההכנסה לביטוח לאומי.</p>
<p class="ye-fine">הדוגמה מתייחסת לגבר תושב ישראל עם 2.25 נקודות זיכוי, עמית מוטב, בלי הכנסות, ניכויים או זיכויים נוספים. החישוב בפועל תלוי בנתונים האישיים.</p>
{ye_note("שימו לב למועד", "<p>ההפקדה נחשבת לשנת 2026 רק אם נקלטה בקופה עד 31.12.2026. העבירו אותה בהקדם.</p>", "alert")}
{ye_todo("לבקש מרואה החשבון חישוב של ההכנסה החייבת הצפויה לשנת 2026, ולבדוק כמה כדאי להפקיד עד סוף השנה.")}""",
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
        "title": "ספירת מלאי",
        "body": f"""
<p>עסק שמחזיק מלאי חייב לערוך ספירת מלאי בסוף שנת המס ולשמור את רשימות הספירה. זו לא רק חובה פורמלית: ערך המלאי בסוף השנה הוא אחד הנתונים שמשפיעים הכי הרבה על הרווח שמדווח, ועל המס שמשלמים עליו.</p>
<h3 class="h6">מה נכלל במלאי?</h3>
<p>בספירת המלאי נכללים רק פריטים שהעסק מוכר במהלך העסקים הרגיל שלו, כלומר סחורה. רכוש קבוע אינו חלק מהמלאי: ריהוט, ציוד, מחשבים, אביזרים וכדומה לא נספרים במלאי.</p>
<h3 class="h6">למה המלאי כל כך חשוב?</h3>
<p>כל שקל של שינוי בערך מלאי הסגירה משנה את הרווח של אותה שנה בדיוק באותו סכום. מלאי סגירה גבוה יותר מגדיל את הרווח, ומלאי סגירה נמוך יותר מקטין אותו.</p>
<div class="ye-example"><p class="ye-example__title">דוגמה להמחשה</p><p>עסק עם מכירות של 1,000,000 ₪, מלאי פתיחה של 200,000 ₪ וקניות של 600,000 ₪. הפער בספירה הוא 50,000 ₪:</p>
{tbl(["", "מלאי סגירה<br>250,000 ₪", "מלאי סגירה<br>200,000 ₪"], [
    ["עלות המכר", "550,000 ₪", "600,000 ₪"],
    ["רווח גולמי", "450,000 ₪", "400,000 ₪"],
    ["שיעור רווח גולמי", "45%", "40%"],
], "ye-table--fit")}
<p>הפרש של 50,000 ₪ בספירה משנה את הרווח ב־50,000 ₪ בדיוק, ואת שיעור הרווח הגולמי בחמש נקודות אחוז.</p></div>
<h3 class="h6">שיעור הרווח הגולמי נבדק</h3>
<p>רשות המסים משווה את שיעור הרווח הגולמי של העסק בין השנים ומול עסקים דומים בענף. שינוי חד בשיעור, כלפי מעלה או כלפי מטה, הוא לרוב הסיבה הראשונה לשאלות בבדיקה. ספירה מדויקת ומתועדת היא הדרך להסביר את המספרים.</p>
{ye_note("חשוב לדעת", ye_bullets(["מלאי הסגירה של השנה הוא מלאי הפתיחה של השנה הבאה. טעות בספירה לא נעלמת: היא עוברת לשנה הבאה ומשפיעה גם על הרווח שלה.", "סופרים בפועל, פריט אחר פריט, ורושמים כמות ועלות. רשימות הספירה צריכות להיות חתומות ונשמרות כחלק מהפנקסים.", "כדאי לסמן בנפרד פריטים פגומים, מיושנים או שאינם ניתנים למכירה, וכן סחורה בדרך וסחורה של אחרים שנמצאת אצלכם."]))}
{ye_todo("לקבוע מועד לספירה סמוך ככל האפשר ל־31 בדצמבר, להכין רשימות ספירה מסודרות, ולתאם עם רואה החשבון את אופן הספירה ואת אופן חישוב ערך המלאי.")}""",
    },
    {
        "title": "האם רכישת רכב תפחית לי את המס השנה?",
        "body": f"""
<p>רבים חושבים שקנייה גדולה לפני סוף השנה, כמו רכב, תקטין את המס. בפועל רכישת רכב <strong>אינה</strong> מפחיתה מס בשנת הרכישה. כך גם כל רכישה של רכוש קבוע, כמו ציוד, מחשבים וריהוט. ואפילו קניית סחורה לא מפחיתה מס: סחורה שלא נמכרה עד סוף השנה נכללת במלאי הסגירה, ולכן היא לא מקטינה את הרווח.</p>
<h3 class="h6">למה?</h3>
<p>רכוש קבוע לא נרשם כהוצאה ביום הקנייה. ההוצאה נפרסת על פני כמה שנים, דרך <strong>פחת</strong>.</p>
<div class="ye-example"><p class="ye-example__title">דוגמה להמחשה</p>
{tbl(["", "סכום"], [
    ["מחיר הרכב", "200,000 ₪"],
    ["פחת שנתי (15%)", "30,000 ₪"],
    ["פחת לחודש", "2,500 ₪"],
    ["פחת לשנת 2026, אם הרכב נקנה בדצמבר (חודש אחד)", "2,500 ₪"],
    ["<strong>חיסכון מרבי במס השנה</strong> (לפי שיעור מס שולי של 50%)", "<strong>1,250 ₪</strong>"],
], "ye-table--amount")}
<p>רכב שנקנה בדצמבר ב־200,000 ₪ יחסוך השנה <strong>1,250 ₪ מס לכל היותר</strong>, ולא עשרות אלפי שקלים.</p></div>
<h3 class="h6">אז מה כן אפשר לעשות?</h3>
<p>הוצאות <strong>שוטפות</strong> מוכרות במלואן בשנה שבה הן משולמות, ולכן הן יכולות להקטין את המס כבר השנה. למשל:</p>
{ye_bullets(["<strong>תיקונים ושיפוץ שוטף:</strong> עבודה ששומרת על מצב הנכס, כמו תיקון, החלפת חלק בלוי או צביעה, היא הוצאה שוטפת שיורדת מההכנסה של אותה שנה. הכלל חל גם על נכס בבעלותכם וגם על נכס שאתם שוכרים. הרחבה, תוספת או שדרוג שמשביחים את הנכס הם השקעה הונית, שנפרסת לאורך השנים דרך פחת. כדאי לעבור על התשלומים הגדולים של השנה ולבדוק לאיזה סוג כל אחד שייך.", "<strong>פרסום ושיווק:</strong> מודעות, קמפיינים ברשתות, שילוט ועיצוב.", "<strong>ייעוץ מקצועי:</strong> ייעוץ עסקי, משפטי או שיווקי.", "<strong>השתלמויות וקורסים מקצועיים</strong>, וספרות מקצועית.", "<strong>תוכנות ומנויים:</strong> תוכנות לעסק, שירותי ענן, אחסון ותחזוקה של אתר.", "<strong>ציוד מתכלה וציוד משרדי</strong> קטן.", "<strong>אחזקה שוטפת:</strong> תחזוקה של ציוד, מערכות ומחשבים."])}
{ye_note("חשוב לדעת", ye_bullets(["ההוצאה צריכה להיות נחוצה לעסק, ולהיות משולמת או מחויבת עד 31 בדצמבר. הוצאה שאין בה צורך לא שווה את זה: היא חוסכת רק חלק מהסכום במס, ואת השאר משלמים מהכיס.", "ההחלטה על רכישת רכב או ציוד צריכה להתבסס על הצורך העסקי ועל התזרים, ולא על הרצון להקטין את המס של השנה."]))}
{ye_todo("לפני רכישה גדולה בסוף השנה, להתייעץ עם רואה החשבון ולבדוק מה תהיה ההשפעה האמיתית שלה על המס.")}""",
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
    {
        "title": "עוסקים פטורים: איפה אתם עומדים מול התקרה?",
        "body": f"""
<p>תקרת העוסק הפטור לשנת 2026 היא <strong>122,833 ₪</strong>. היא נבדקת לפי סך ההכנסות מהעסק לפני הוצאות, ומשכורת כשכיר לא נכללת בה. השנה מסתיימת בעוד כמה שבועות, וזה הזמן לבדוק את המספרים.</p>
<ol class="ye-steps"><li><strong>מה המחזור עד היום?</strong> סכמו את כל הקבלות שהוצאתם השנה.</li><li><strong>מה עוד צפוי להיכנס?</strong> עבודות שהסתיימו ותשלומים שמגיעים עד סוף דצמבר.</li><li><strong>כמה נשאר עד התקרה?</strong> אם אתם קרובים, תכננו מראש ולא אחרי שהתקרה כבר נחצתה.</li></ol>
{ye_note("עברתם את התקרה?", "<p>מאותו שלב צריך להירשם כעוסק מורשה ולהוסיף מע״מ לחשבוניות. כשמטפלים בזה בזמן, אפשר לעדכן מחירים ולהודיע ללקוחות מראש. כשלא, המע״מ עלול לצאת מהכיס שלכם.</p>", "alert")}
<p><a class="ye-link" href="../{OSEK_SLUG}/">עוסק פטור בשנת 2026: המדריך המלא</a></p>
{ye_todo_t("לא בטוחים איפה אתם עומדים?", "שלחו לנו את סיכום ההכנסות של 2026, ונבדוק יחד אם להישאר עוסק פטור או להתכונן למעבר.")}""",
    },
    {
        "title": "משרתי מילואים: נקודות זיכוי על ימי השירות",
        "body": f"""
<p>שירתתם כלוחמים במילואים? מ־2026 זה מתבטא גם בתלוש. מי שצבר מספיק ימי שירות בשנה הקודמת מקבל תוספת נקודות זיכוי, כלומר פחות מס בכל חודש.</p>
{tbl(["ימי שירות בשנה הקודמת", "בשנים 2026–2027", "מ־2028 (על שירות מ־2027)"], [
    ["20–29", "–", "0.75"],
    ["30–39", "0.5", "0.75"],
    ["40–49", "0.75", "0.75 ועוד תוספת"],
    ["50 ומעלה", "1", "0.75 ועוד תוספת"],
])}
{ye_bullets(["<strong>התוספת:</strong> רבע נקודה על כל 5 ימים נוספים. ב־2026–2027 מעבר ל־50 ימים, ומ־2028 מעבר ל־20 ימים.", "<strong>תקרה:</strong> עד 4 נקודות זיכוי, בכל השנים."])}
<p><a class="ye-link" href="../{CALC_SLUG}/">בדקו במחשבון השכר כמה זה שווה לכם בתלוש</a></p>
{ye_todo("לבקש מצה״ל אישור זכאות ולהגיש אותו למעסיק עם טופס 101 מעודכן. אם ההטבה לא הופיעה בתלוש, אפשר לקבל אותה בדוח השנתי.")}""",
    },
    {
        "title": "סיימתם תואר? יש לכם נקודות זיכוי",
        "body": f"""
<p>הזיכוי מתחיל בשנת המס שאחרי סיום הלימודים, וניתן ליחיד תושב ישראל לכמה שנים, כמספר שנות הלימוד ועד תקרה:</p>
{tbl(["תואר", "נקודות זיכוי", "לכמה שנים"], [
    ["ראשון (למי שסיים מ־2023)", "1", "עד 3 שנות מס"],
    ["שני", "0.5", "עד 2 שנות מס"],
])}
<p><a class="ye-link" href="../{CALC_SLUG}/">בדקו במחשבון השכר כמה זה שווה לכם בתלוש</a></p>
{ye_todo("לצרף אישור זכאות לתואר לטופס 101, ולבדוק שהזיכוי מופיע בתלוש.")}""",
    },
    {
        "title": "קרוב נטול יכולת וילד עם מוגבלות",
        "body": f"""
{ye_bullets(["<strong>ילד עם נכות או עיוורון:</strong> אפשר לבחור בין 2 נקודות זיכוי לבין זיכוי של 35% מההוצאות. במקרים מסוימים גם הפרעות קשב וריכוז נכללות בהגדרה.", "<strong>קרוב שמאושפז במוסד מיוחד:</strong> זיכוי של 35% על החלק של ההוצאות שעולה על 12.5% מההכנסה החייבת שלכם.", "<strong>תנאי הכנסה:</strong> ההכנסה השנתית החייבת של הקרוב עם המוגבלות עד 188,000 ₪ ליחיד, או עד 301,000 ₪ לבני זוג (תקרות 2026)."])}
{ye_note("למה לפני סוף השנה?", "<p>תשלום שתקדימו לדצמבר ייכנס כבר לדוח השנתי של 2026.</p>")}""",
    },
    {
        "title": "תרומות: 35% חוזרים אליכם",
        "body": f"""
<p>תרומה למוסד מוכר מחזירה לכם חלק מהסכום כזיכוי ממס:</p>
{tbl(["", "זיכוי"], [["אדם פרטי", "35% מהתרומה"], ["חברה", "23%, לפי שיעור מס החברות"]], "ye-table--amount")}
{ye_bullets(["<strong>סכומים מזכים:</strong> מ־207 ₪ ועד 10,354,816 ₪.", "<strong>תקרה:</strong> 30% מההכנסה החייבת.", "<strong>מה שלא נוצל:</strong> יתרת הזיכוי עוברת לשלוש השנים הבאות."])}
{ye_todo("לתרום עד 31 בדצמבר למוסד שמוכר לפי סעיף 46, ולשמור את הקבלה.")}""",
    },
    {
        "title": "הפסדתם בשוק ההון?",
        "body": f"""
<p>מימשתם השנה רווחים? אפשר לקזז אותם מול ניירות ערך שנמצאים בהפסד, בתנאי שמוכרים אותם עד <strong>31.12.2026</strong>. הפסד הון מניירות ערך אפשר לקזז מול:</p>
{ye_bullets(["רווחי הון שמומשו השנה, ממכירת ניירות ערך וגם ממכירת נכסים אחרים.", "ריבית ודיבידנד מניירות ערך, בתנאים שקבועים בחוק."])}
{ye_note("הפסד שלא נוצל לא הולך לאיבוד", "<p>הוא עובר לשנים הבאות, אבל רק אם מדווחים עליו בדוח השנתי. וחשוב לא פחות: המכירה צריכה להיות הגיונית גם מבחינת ההשקעה, ולא רק בגלל המס.</p>")}
{ye_todo("לבקש דוח רווח והפסד לשנת 2026 מכל חשבונות ההשקעה, בארץ ובחו״ל, ולשלוח לנו. נבדוק יחד מה כדאי לממש לפני סוף השנה.")}""",
    },
    {
        "title": "דירה להשכרה בחו״ל: איזה מסלול משתלם?",
        "body": f"""
<p>על שכירות מנכס מחוץ לישראל משלמים מס בישראל, ויש שני מסלולים לבחירה:</p>
{tbl(["", "מסלול 15%", "הכנסות פחות הוצאות"], [
    ["הבסיס למס", "כל דמי השכירות", "הרווח אחרי הוצאות"],
    ["הוצאות", "רק פחת", "כל ההוצאות הקשורות, כולל פחת"],
    ["שיעור המס", "15%", "המס השולי שלכם"],
    ["מס ששולם בחו״ל", "לא מקוזז", "מקוזז כזיכוי"],
])}
<p>כשיש הוצאות גבוהות, כמו ריבית משכנתא, תיקונים ודמי ניהול, או כששילמתם מס משמעותי במדינה שבה נמצא הנכס, כדאי לחשב גם את המסלול השני.</p>
<p><a class="ye-link" href="../{RENT_SLUG}/">מיסוי הכנסות מדמי שכירות: המדריך המלא</a></p>
{ye_todo("לאסוף את ההכנסות וההוצאות של הנכס לשנת 2026 ואת אישורי המס ששולם בחו״ל. נחשב יחד את שני המסלולים.")}""",
    },
    {
        "title": "תביעות משפטיות: לעדכן אותנו לפני סגירת הדוחות",
        "body": f"""
<p>הוגשה נגדכם תביעה משפטית? גם אם היא עוד לא הסתיימה, היא עשויה להשפיע על הדוחות. כדי שנוכל להציג אותה נכון, העבירו אלינו:</p>
{ye_checks(["<strong>פרטי התביעה:</strong> מי תובע, על מה, ובאיזה שלב נמצא ההליך.", "<strong>חוות דעת של עורך הדין</strong> על סיכויי התביעה.", "<strong>הסכום הנתבע</strong>, והערכה של עורך הדין לסכום שעשוי להשתלם."])}
{ye_todo("לבקש מעורך הדין חוות דעת מעודכנת לסוף 2026 ולשלוח לנו אותה יחד עם פרטי התביעה.")}""",
    },
]


# Year-end topics in the order the firm chose; the page numbers them and lists them in a table of contents.
YE_ORDER = [
    "קרן השתלמות: להשלים הפקדות לפני 31 בדצמבר",
    "פנסיה לעצמאים: כמה להפקיד וכמה חוסכים במס",
    "ספירת מלאי",
    "דחיית הכנסות והקדמת הוצאות: לתזמן נכון את סוף השנה",
    "האם רכישת רכב תפחית לי את המס השנה?",
    "הפסדתם בשוק ההון?",
    "חובות אבודים: לבדוק לפני סוף השנה מה כבר לא ייגבה",
    "תביעות משפטיות: לעדכן אותנו לפני סגירת הדוחות",
    "קופת גמל להשקעה: לנצל את תקרת ההפקדה לשנת 2026",
    "משרתי מילואים: נקודות זיכוי על ימי השירות",
    "סיימתם תואר? יש לכם נקודות זיכוי",
    "דירה להשכרה בחו״ל: איזה מסלול משתלם?",
    "קרוב נטול יכולת וילד עם מוגבלות",
    "מגיל 60: מס מופחת על רווחי הון",
    "תרומות: 35% חוזרים אליכם",
    "עוסקים פטורים: איפה אתם עומדים מול התקרה?",
    "רווחים כלואים: לבדוק את יחס הרווח למחזור",
    "גמלאים: השקעה לפי תיקון 190",
    "שכירים: לנצל את הטבות המס בפנסיה",
]
_ye_by_title = {x["title"]: x for x in YEAR_END}
assert sorted(_ye_by_title) == sorted(YE_ORDER), "YE_ORDER must list every year-end topic exactly once"

# ---------------------------------------------------------------------------
# Personal year-end checklist: the visitor ticks what is relevant, the ticks stay
# on their device (localStorage), and "הורדה כ־PDF" prints only the ticked items.
# One short line per year-end topic, in the same order as the year-end page.
# ---------------------------------------------------------------------------
CHECKLIST_SLUG = "year-end-checklist"
assert ("list", "הרשימה שלי לסוף השנה", "מסמנים מה רלוונטי ומורידים PDF", f"{YEAR_END_SLUG}/") in TOOLS
CHECKLIST_TITLE = "הרשימה שלי לסוף השנה"
CHECKLIST_DESC = "רשימת בדיקה אישית לסוף שנת 2026: מסמנים את הנושאים הרלוונטיים, הרשימה נשמרת במכשיר ואפשר להוריד אותה כ־PDF."
CHECKLIST = {
    "קרן השתלמות: להשלים הפקדות לפני 31 בדצמבר": ("קרן השתלמות", "להשלים הפקדות שייקלטו בקופה עד 31.12 ולנצל את תקרות הניכוי והפטור"),
    "פנסיה לעצמאים: כמה להפקיד וכמה חוסכים במס": ("פנסיה לעצמאים", "לבדוק כמה כדאי להפקיד לפנסיה כדי לנצל את הטבות המס"),
    "ספירת מלאי": ("ספירת מלאי", "לספור את הסחורה לסוף השנה ולתעד את הספירה"),
    "דחיית הכנסות והקדמת הוצאות: לתזמן נכון את סוף השנה": ("דחיית הכנסות והקדמת הוצאות", "לבדוק אילו הוצאות להקדים ואילו הכנסות לדחות לינואר"),
    "האם רכישת רכב תפחית לי את המס השנה?": ("רכישת רכב", "לדעת שרכישת רכב או ציוד לא מקטינה את המס השנה, ולבחון הוצאות שוטפות"),
    "הפסדתם בשוק ההון?": ("הפסדים בשוק ההון", "לבחון מימוש הפסדים לקיזוז מול רווחים שמומשו השנה, עד 31.12"),
    "חובות אבודים: לבדוק לפני סוף השנה מה כבר לא ייגבה": ("חובות אבודים", "לרכז חובות שלא ייגבו ואת המסמכים על ניסיונות הגבייה"),
    "תביעות משפטיות: לעדכן אותנו לפני סגירת הדוחות": ("תביעות משפטיות", "להעביר לנו פרטי תביעות שהוגשו נגדי וחוות דעת של עורך הדין"),
    "קופת גמל להשקעה: לנצל את תקרת ההפקדה לשנת 2026": ("קופת גמל להשקעה", "לבדוק כמה הפקדתי השנה וכמה נשאר עד התקרה"),
    "משרתי מילואים: נקודות זיכוי על ימי השירות": ("משרתי מילואים", "להוציא אישור זכאות מצה״ל ולעדכן טופס 101"),
    "סיימתם תואר? יש לכם נקודות זיכוי": ("סיום תואר", "לבדוק זכאות לנקודות זיכוי על התואר ולעדכן טופס 101"),
    "דירה להשכרה בחו״ל: איזה מסלול משתלם?": ("דירה להשכרה בחו״ל", "לבחור מסלול מס להכנסה מההשכרה ולרכז אישורים על מס ששולם בחו״ל"),
    "קרוב נטול יכולת וילד עם מוגבלות": ("קרוב נטול יכולת או ילד עם מוגבלות", "לבדוק זכאות לזיכוי ולהקדים תשלומים עד סוף השנה"),
    "מגיל 60: מס מופחת על רווחי הון": ("מס מופחת על רווחי הון מגיל 60", "לבדוק אם מגיע לי מס מופחת ולהוציא טופס 867 מהבנק"),
    "תרומות: 35% חוזרים אליכם": ("תרומות", "לרכז קבלות על תרומות למוסדות מוכרים"),
    "עוסקים פטורים: איפה אתם עומדים מול התקרה?": ("עוסק פטור", "לבדוק את המחזור המצטבר של השנה מול תקרת העוסק הפטור"),
    "רווחים כלואים: לבדוק את יחס הרווח למחזור": ("רווחים כלואים", "לבדוק את יחס הרווח למחזור בחברה ולשקול הגדלת שכר בעל השליטה"),
    "גמלאים: השקעה לפי תיקון 190": ("גמלאים: תיקון 190", "לבדוק אם השקעה לפי תיקון 190 מתאימה לי"),
    "שכירים: לנצל את הטבות המס בפנסיה": ("שכירים: פנסיה", "לבדוק בתלוש את ההפקדות לפנסיה ואת ניצול הטבות המס"),
}
assert sorted(CHECKLIST) == sorted(YE_ORDER), "CHECKLIST must have one line for every year-end topic"
TICK_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>')
LIST_ICON = ('<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" '
             'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="3" width="16" height="18" rx="2"/>'
             '<path d="M8 8.5l1.5 1.5 3-3M8 15l1.5 1.5 3-3M15 9h1.5M15 15.5h1.5"/></svg>')
YEAR_END = [_ye_by_title[t] for t in YE_ORDER]


HE_MONTHS = ["ינואר", "פברואר", "מרץ", "אפריל", "מאי", "יוני", "יולי", "אוגוסט", "ספטמבר", "אוקטובר", "נובמבר", "דצמבר"]


def page_dates(published, updated):
    """Dates under the title of every page with figures (ISO yyyy-mm-dd).
    'published' never changes; bump 'updated' whenever the page's content changes."""
    def he(d):
        y, m, day = d.split("-")
        return f'<time datetime="{d}">{int(day)} ב{HE_MONTHS[int(m) - 1]} {y}</time>'
    return ('<p class="page-hero__updated fade-up" style="--d:200ms">'
            '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
            f'<span>פורסם באתר: {he(published)}</span><i aria-hidden="true">·</i><span>עודכן לאחרונה: {he(updated)}</span></p>')


def year_end_page():
    p = "../"
    sections = "".join(
        f"""
      <section class="ye-section fade-up" style="--i:{min(k, 3)}" aria-labelledby="ye-{k + 1}">
        <div class="ye-section__top">
          <p class="ye-section__num" aria-hidden="true">{k + 1:02d}</p>
          <button type="button" class="ye-pick" data-id="{k + 1}" aria-pressed="false" aria-label="רלוונטי לי: {CHECKLIST[s['title']][0]}">
            <span class="ye-pick__box" aria-hidden="true">{TICK_SVG}</span><span class="ye-pick__off">רלוונטי לי</span><span class="ye-pick__on">נוסף לרשימה שלי</span></button>
        </div>
        <h2 class="h4" id="ye-{k + 1}">{s['title']}</h2>
        <div class="ye-section__body">{s['body']}
        </div>
      </section>"""
        for k, s in enumerate(YEAR_END))
    toc = "".join(f'<li><a href="#ye-{k + 1}"><span>{k + 1:02d}</span>{x["title"]}</a></li>' for k, x in enumerate(YEAR_END))
    return f"""{head(p, f"{YEAR_END_TITLE} | {FIRM_FULL}", YEAR_END_DESC, url=f"{SITE_URL}{YEAR_END_SLUG}/")}
{header(p)}
<main id="main">
  <section class="page-hero page-hero--photo">
    <div class="page-hero__media" aria-hidden="true">{picture(p, "hero-photo", "", "100vw", eager=True)}</div>
    <div class="container">
      {back_top(p)}
      <p class="tags fade-up"><span>סוף שנה 2026</span><i></i><span>ידע מקצועי</span></p>
      <h1 class="h2 split">{YEAR_END_TITLE}</h1>
      {page_dates(YEAR_END_PUBLISHED, YEAR_END_UPDATED)}
      <a class="btn ye-pdf fade-up" style="--d:300ms" href="{p}{YEAR_END_PDF}" download="המלצות-סוף-שנת-2026-אלירז.pdf"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M12 3v12m0 0l-5-5m5 5l5-5M5 21h14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>הורדת כל ההמלצות כ־PDF</a>
    </div>
  </section>
  <article class="article ye">
    <div class="article__inner">
      <p class="ye-howto fade-up"><span class="ye-howto__box" aria-hidden="true">{TICK_SVG}</span><span>סמנו <strong>„רלוונטי לי”</strong> בנושאים שמתאימים לכם, ובסוף הדף הפיקו את הרשימה האישית שלכם.</span></p>
      <nav class="ye-toc fade-up" aria-label="תוכן העניינים"><p class="ye-toc__title">בדף הזה</p><ol class="ye-toc__list">{toc}</ol></nav>
      <div class="ye-stack" data-picks="ye2026">{sections}
      </div>
      <div class="ye-make fade-up" data-picks-end="ye2026">
        <a class="btn btn--dark ye-make__btn" href="{p}{CHECKLIST_SLUG}/">{LIST_ICON}<span>הפק רשימה (<span class="ye-make__n">0</span>)</span><span aria-hidden="true">←</span></a>
        <p class="ye-make__none">עוד לא סימנתם נושאים. סמנו „רלוונטי לי” בנושאים שמתאימים לכם, ואז תוכלו להפיק רשימה.</p>
      </div>
      <p class="article__note fade-up">המידע כללי בלבד ואינו מחליף ייעוץ מקצועי אישי. הסכומים והשיעורים מתייחסים לשנת המס 2026, וההטבות כפופות לתנאים הקבועים בחוק.</p>
      <div class="article__cta fade-up">
        <p class="h5">רוצים לבדוק מה מתאים לכם לפני סוף השנה?</p>
        <div class="article__cta-actions"><a class="btn btn--outline" href="{p}">חזרה לדף הראשי</a><a class="btn btn--dark" href="{TEL}">יצירת קשר</a>{WA_BTN}</div>
      </div>
    </div>
  </article>
</main>
{footer(p)}"""


def checklist_page():
    p = "../"
    tick = TICK_SVG
    items = "".join(
        f"""
        <li class="cl-item" data-id="{k + 1}"><label><input type="checkbox"><span class="cl-box" aria-hidden="true">{tick}</span>
          <span class="cl-txt"><b>{CHECKLIST[t][0]}</b><small>{CHECKLIST[t][1]}</small></span><span class="cl-num" aria-hidden="true">{k + 1:02d}</span></label></li>"""
        for k, t in enumerate(YE_ORDER))
    return f"""{head(p, f"{CHECKLIST_TITLE} | {FIRM_FULL}", CHECKLIST_DESC, url=f"{SITE_URL}{CHECKLIST_SLUG}/")}
{header(p)}
<main id="main">
  <section class="page-hero page-hero--photo">
    <div class="page-hero__media" aria-hidden="true">{picture(p, "hero-photo", "", "100vw", eager=True)}</div>
    <div class="container">
      {back_top(p)}
      <p class="tags fade-up"><span>סוף שנה 2026</span><i></i><span>כלי</span></p>
      <h1 class="h2 split">{CHECKLIST_TITLE}</h1>
      <p class="page-hero__lead fade-up" style="--d:200ms">כאן מופיעים הנושאים שסימנתם „רלוונטי לי” בדף ההמלצות. הרשימה נשמרת במכשיר שלכם, ואפשר להוריד אותה כ־PDF.</p>
    </div>
  </section>
  <article class="article cl" data-checklist="ye2026">
    <div class="article__inner">
      <div class="cl-print-head" aria-hidden="true"><b>{FIRM_FULL}</b><span>{CHECKLIST_TITLE} · סוף שנת 2026</span></div>
      <h2 class="h4 cl-title fade-up">הנושאים הרלוונטיים שלי לטיפול</h2>
      <ul class="cl-list fade-up">{items}
      </ul>
      <p class="cl-empty">עוד לא סימנתם נושאים. סמנו „רלוונטי לי” בנושאים שבדף <a class="ye-link" href="{p}{YEAR_END_SLUG}/">המלצות לסוף שנת 2026</a>.</p>
      <div class="cl-actions fade-up">
        <button type="button" class="btn btn--dark cl-pdf"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M12 3v12m0 0l-5-5m5 5l5-5M5 21h14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>הורדה כ־PDF</button>
        <button type="button" class="cl-reset">ניקוי הסימונים</button>
      </div>
      <p class="cl-hint fade-up">בחלון שייפתח בחרו „שמירה כ־PDF”. הקובץ יכלול רק את הנושאים שסימנתם.</p>
      <p class="cl-more fade-up">להוספת נושאים ולהסבר המלא: <a class="ye-link" href="{p}{YEAR_END_SLUG}/">המלצות לסוף שנת 2026</a></p>
      <div class="article__cta fade-up">
        <p class="h5">רוצים שנעבור יחד על הרשימה?</p>
        <div class="article__cta-actions"><a class="btn btn--outline" href="{p}">חזרה לדף הראשי</a><a class="btn btn--dark" href="{TEL}">יצירת קשר</a>{WA_BTN}</div>
      </div>
    </div>
  </article>
</main>
{footer(p)}"""


def year_end_print_page():
    """All year-end topics on plain A4 pages, the source of the downloadable PDF.
    Written to tools/print/ (not published); tools/make-year-end-pdf.js turns it into YEAR_END_PDF."""
    p = "../../"
    def he(d):
        y, m, day = d.split("-")
        return f"{int(day)} ב{HE_MONTHS[int(m) - 1]} {y}"
    toc = "".join(f'<li><span>{k + 1:02d}</span>{t}</li>' for k, t in enumerate(YE_ORDER))
    sections = "".join(
        f"""
    <section class="pr-sec">
      <p class="ye-section__num">{k + 1:02d}</p>
      <h2 class="h4">{x['title']}</h2>
      <div class="ye-section__body">{x['body']}</div>
    </section>"""
        for k, x in enumerate(YEAR_END))
    html = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
  <meta charset="utf-8">
  <title>{YEAR_END_TITLE} | {FIRM_FULL}</title>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Assistant:wght@400;500;600&family=Heebo:wght@800&display=swap">
  <link rel="stylesheet" href="{p}assets/styles.css">
  <link rel="stylesheet" href="print.css">
</head>
<body class="pr">
  <header class="pr-cover">
    <div class="pr-brand">{logo(p, "pr-logo")}<b>{FIRM_FULL}</b></div>
    <h1 class="h2">{YEAR_END_TITLE}</h1>
    <p class="pr-date">עודכן לאחרונה: {he(YEAR_END_UPDATED)}</p>
    <div class="pr-contact">
      <ul>
        <li>טלפון: <bdi dir="ltr">{PHONE}</bdi></li>
        <li>וואטסאפ: <bdi dir="ltr">050-520-4016</bdi></li>
        <li>דוא״ל: <bdi dir="ltr">{EMAIL}</bdi></li>
        <li>{ADDRESS}</li>
        <li>אתר: <bdi dir="ltr">eliraz.co.il</bdi></li>
      </ul>
      <figure><img src="{p}assets/img/qr-eliraz.svg" alt="קוד QR לאתר"><figcaption>סרקו לכניסה לאתר</figcaption></figure>
    </div>
    <nav class="pr-toc"><p class="ye-toc__title">בקובץ הזה</p><ol>{toc}</ol></nav>
  </header>
  <main>{sections}
    <p class="pr-note">המידע כללי בלבד ואינו מחליף ייעוץ מקצועי אישי. הסכומים והשיעורים מתייחסים לשנת המס 2026, וההטבות כפופות לתנאים הקבועים בחוק.</p>
    <p class="pr-end">רוצים לבדוק מה מתאים לכם לפני סוף השנה? <b>התקשרו: <bdi dir="ltr">{PHONE}</bdi></b> · <bdi dir="ltr">eliraz.co.il</bdi></p>
  </main>
</body>
</html>"""
    # links inside the topics point at other pages of the site: make them absolute for the PDF
    return html.replace('href="../', f'href="{SITE_URL}')


# ---------------------------------------------------------------------------
# Old-age pension guide (National Insurance) — linked from the hero list and the
# "ביטוח לאומי" service tab. Text and amounts as supplied by the firm (2026).
# ---------------------------------------------------------------------------
OAP_TITLE = "קצבת אזרח ותיק (זיקנה)"
OAP_DESC = "קצבת אזרח ותיק מביטוח לאומי: זכאות וגיל, סכומי 2026, מבחן הכנסות, קצבה חלקית, תוספת דחייה, ביטוח בריאות ודוגמאות מספריות."


def S(ref):
    """A statute reference such as 244(א), kept in reading order inside RTL text."""
    return f'<bdi dir="ltr">{ref}</bdi>'


def callout(title, body):
    return f'<div class="ye-example"><p class="ye-example__title">{title}</p>{body}</div>'


def h3(t):
    return f'<h3 class="h6">{t}</h3>'




OAP = [
    {
        "title": "זכאות וגיל",
        "body": tbl(["נושא", "כלל", "מקור חוקי"], [
            ["גיל פרישה, גבר", "67", "חוק גיל פרישה, התשס\"ד–2004"],
            ["גיל פרישה, אישה", "62 עד 65, לפי חודש ושנת הלידה", "חוק גיל פרישה והתוספת לו, לאחר תיקון חוק ההסדרים התשפ\"ב–2021"],
            ["ילידת 1960", "62 ו־4 חודשים", "כנ\"ל"],
            ["ילידת 1961", "62 ו־8 חודשים", "כנ\"ל"],
            ["ילידת 1962", "63", "כנ\"ל"],
            ["ילידת 1963", "63 ו־3 חודשים (ומשם עלייה של 3 חודשים לשנת לידה, עד 65 לילידות 1970 ואילך)", "כנ\"ל"],
            ["הזיקה בחוק הביטוח הלאומי", "\"גיל הפרישה\" הוא הגיל הקבוע בחוק גיל פרישה", "חוק הביטוח הלאומי [נוסח משולב], התשנ\"ה–1995, סעיף 1"],
            ["מבחן הכנסות", "מגיל הפרישה ועד גיל 70", "סעיף 245"],
            ["מגיל 70", "קצבה מלאה, בלי מבחן הכנסות", "סעיף 245"],
        ]),
    },
    {
        "title": "סכום הקצבה (2026)",
        "body": tbl(["רכיב", "סכום", "מקור חוקי"], [
            ["קצבה בסיסית ליחיד", "1,838 ₪", f"סעיף {S('244(א)')}"],
            ["תוספת ותק: 2% לכל שנת ביטוח, עד 50%", "עד 919 ₪", "סעיף 248"],
            ["קצבה עם ותק מלא (25 שנים ומעלה)", "2,757 ₪", ""],
            ["תוספת לבן זוג (רק כשבן הזוג לא מקבל קצבה משלו)", "924 ₪, ועליה מחושבים גם הוותק והדחייה", f"סעיפים {S('244(ב)')}, 247"],
            ["עדכון שנתי", "בכל ינואר, לפי עדכון הסכום הבסיסי", "סעיף 2"],
        ]),
    },
    {
        "title": "מבחן ההכנסות ותקרות 2026",
        "body": h3("3.1 מה נספר כהכנסה של התובעת") + f"""
{ye_bullets(["<strong>נספר:</strong> הכנסה מעבודה כשכירה או כעצמאית, כולל הבראה, ביגוד, מענקים והפרשי שכר. וגם הכנסה משכירות, ריבית ונכסים.", "<strong>לא נספר:</strong> הכנסה מפנסיה, מישראל או מחוץ לארץ."])}
<p>ההכנסה נבדקת על בסיס שנתי, לפי שנת מס (סעיף 245, וסעיף 1: "שנת מס" כמשמעותה בפקודת מס הכנסה, כלומר שנה קלנדרית).</p>
{h3("3.2 תקרות: הכנסה מעבודה בלבד (ברוטו לחודש)")}
{tbl(["מצב", "יחיד", "עם בן זוג העונה להגדרה"], [["קצבה מלאה", "עד 10,113 ₪", "עד 13,484 ₪"], ["קצבה חלקית", "10,113 עד 14,402 ₪", "13,484 עד 20,082 ₪"], ["אין קצבה", "מעל 14,402 ₪", "מעל 20,082 ₪"]])}
{h3("3.3 תקרות: הכנסה שלא מעבודה בלבד")}
{tbl(["מצב", "יחיד", "עם בן זוג"], [["קצבה מלאה", "עד 30,339 ₪", "עד 40,452 ₪"], ["אין קצבה", "מעל 34,627 ₪", "מעל 47,050 ₪"]])}
{h3("3.4 הכנסה משני הסוגים")}
{tbl(["הרכב", "התנאי לקצבה מלאה"], [["יחיד", "עבודה מתחת ל־10,113 ₪ וגם הכנסה שלא מעבודה מתחת ל־20,226 ₪"], ["עם בן זוג", "עבודה מתחת ל־13,484 ₪ וגם הכנסה שלא מעבודה מתחת ל־26,968 ₪"]])}
<p>מקור התקרות: סעיף {S('245(ג)')} ולוח ט'1. תקרת היחיד היא 73.45% מהשכר הממוצע (13,769 ₪). תקרת הזוג היא תקרת היחיד ועוד שליש (10,113 × 4/3).</p>""",
    },
    {
        "title": "קצבה חלקית",
        "body": f"""
{callout("הנוסחה", f"<p>(סעיף {S('245(ב)')}): קצבה חלקית = הקצבה המלאה פחות 60% מההכנסה שמעל התקרה.</p>")}
{ye_note("חשוב לדעת", "<p>ההפחתה היא 60% מההכנסה העודפת, ולא 60% מהקצבה.</p>")}
{ye_bullets(["<strong>קצבה מינימלית: 184 ₪.</strong> מתחתיה לא משולמת קצבה, ומכאן נגזרת התקרה העליונה. ליחיד עם ותק מלא: 10,113 + (2,757 פחות 184) / 0.6 = כ־14,402 ₪.", "התקרה העליונה תלויה בגובה הקצבה. מי שיש לו ותק נמוך מאבד את הקצבה בהכנסה נמוכה יותר."])}
{callout("דוגמה", "<p>יחיד עם ותק מלא, הכנסה של 11,113 ₪. העודף הוא 1,000 ₪, ההפחתה היא 600 ₪, והקצבה החלקית היא 2,157 ₪.</p>")}""",
    },
    {
        "title": "מי נחשב \"בן זוג העונה להגדרה\"",
        "body": f"""
<p>השאלה הזו קובעת אם על התובעת חלה תקרת היחיד (10,113 ₪) או תקרת הזוג (13,484 ₪).</p>
{tbl(["תנאי", "פירוט", "מקור"], [
    ["משך הקשר", "בן זוג, או ידוע בציבור שגר יחד, שנה אחת לפחות", f"סעיף {S('247(3)')}"],
    ["גיל 70 ומעלה", "עונה להגדרה, בלי קשר להכנסה שלו", f"סעיף {S('247(3)(א)')}"],
    ["גיל 50 עד 70", "עונה להגדרה רק אם הכנסתו לא עולה על הסכום בלוח ט', פרט 1 (כ־7,848 ₪ לחודש ב־2026)", f"סעיף {S('247(3)')}, לוח ט'"],
    ["מה נחשב הכנסה של בן הזוג", f"כל המקורות שבסעיף 2 לפקודת מס הכנסה, כולל פנסיה (סעיף {S('2(5)')})", "סעיף 238; תקנה 1 לתקנות הביטוח הלאומי (קביעת הכנסה בביטוח זיקנה ושאירים), התשל\"ז–1976"],
    ["אם בן הזוג לא עונה להגדרה", "ההכנסה המרבית של התובעת מחושבת כיחיד", "פסיקת בית הדין לעבודה"],
    ["בן זוג שמקבל קצבה משלו", "יכול לעמוד בהגדרה, אבל לא משולמת עבורו תוספת לבן זוג", ""],
])}
{ye_note("הבחנה חשובה", "<p>פנסיה לא נספרת במבחן ההכנסות של התובעת עצמה, אבל כן נספרת כשבודקים אם בן הזוג עונה להגדרה. אלה שתי בדיקות נפרדות.</p>")}""",
    },
    {
        "title": "תוספת דחייה",
        "body": f"""
{h3("6.1 לשון החוק")}
{tbl(["סעיף", "תוכן"], [
    [S('249(א)'), "הקצבה תוגדל ב־5% לכל שנה שבה הייתה הכנסה ממשלח יד שמנעה זכאות לקצבה. התוספת מחושבת על הקצבה כולל הוותק, ומשולמת לכל החיים"],
    [S('249(ב)'), "\"מבוטח שהיתה לו הכנסה כאמור במשך תשעה חודשים לפחות מתוך שנה פלונית יראו, לענין סעיף זה, כאילו היתה לו הכנסתו זו במשך כל השנה\""],
    [S('249(ג)'), "התוספת חלה גם על מי שוויתר על קצבה חלקית לפי סעיף 245"],
])}
{h3("6.2 העקרונות")}
{ye_bullets(["<strong>מה מזכה:</strong> רק דחייה בגלל הכנסה מעבודה (שכירות או עצמאית). מי שנחסם רק בגלל הכנסות שלא מעבודה לא מקבל תוספת.", "<strong>אין חישוב יחסי:</strong> שנה עם 9 חודשים לפחות נחשבת שנה מלאה. פחות מ־9 חודשים לא מזכה בכלום.", "<strong>ויתור:</strong> מותר לוותר על קצבה חלקית, וגם הוויתור מזכה בתוספת.", "<strong>הגשה באיחור:</strong> לא פוגעת בזכאות לתוספת. השנים שבהן לא התקבלה קצבה נספרות.", "<strong>המקסימום:</strong> עד גיל 70. לגבר עד 15%. לאישה עד 40%, לפי גיל הפרישה שלה."])}
{h3("6.3 שנת גיל מול שנת מס: פסק דין מיאסניק")}
<p>בעב"ל 34107-04-21 (מיאסניק נ' המוסד לביטוח לאומי, בית הדין הארצי לעבודה, 1.6.2022) נקבעה הבחנה:</p>
{tbl(["שאלה", "התשובה", "הבסיס"], [
    ["האם מגיעה קצבה בשנה מסוימת?", "לפי שנת מס (קלנדרית), על בסיס ההכנסה השנתית", "סעיפים 245 ו־1"],
    ["איך סופרים את שנות הדחייה?", "לפי שנת גיל, כלומר מיום ההגעה לגיל הפרישה (\"הגיל הכרונולוגי\")", "סעיף 249"],
])}
<p><strong>העובדות בפסק הדין:</strong> המבוטחת הגיעה לגיל הפרישה ביוני 2012, ושנות הדחייה נספרו מיולי עד יוני. ב־2017 עבדה רק 6 חודשים, ולכן ההכנסה השנתית לא עברה את התקרה, והיא קיבלה קצבה רטרואקטיבית לכל 2017. בשנת הגיל החמישית נשארו 6 חודשי דחייה בלבד, פחות מ־9, ולכן לא קיבלה תוספת על אותה שנה.</p>
{ye_note("המשמעות", "<p>חודש נספר כחודש דחייה רק אם ההכנסה השנתית בשנת המס שבה הוא נמצא עוברת את התקרה השנתית (ליחיד: 12 × 10,113 = כ־121,356 ₪).</p>")}""",
    },
    {
        "title": "ביטוח בריאות ודמי ביטוח",
        "body": f"""
{tbl(["מצב", "מה משלמים"], [
    ["מקבלת קצבה ויש לה הכנסה אחרת", "פטורה מדמי ביטוח בריאות על ההכנסה האחרת, כולל ההכנסה מעבודה"],
    ["אישה נשואה שמקבלת קצבה ובעלה מבוטח", "פטורה מדמי ביטוח בריאות גם על הקצבה"],
    ["יחיד שמקבל קצבה (בלי השלמת הכנסה)", "237 ₪ לחודש, מנוכים מהקצבה"],
    ["גבר עם תוספת לאשתו, או שני בני זוג שמקבלים קצבה", "340 ₪ לחודש, מנוכים מהקצבה של הגבר"],
    ["מקבל השלמת הכנסה", "מינימום 123 ₪"],
    ["עצמאית שמקבלת קצבה: דמי ביטוח לאומי על ההכנסה מעבודה", "0.26% עד 7,703 ₪, ו־0.78% מעל זה"],
    ["מי שאינה מקבלת קצבה (כולל מי שוויתרה)", "משלמת ביטוח בריאות על ההכנסה מעבודה, בערך 3.23% עד 7,703 ₪ ו־5.17% מעל זה"],
])}
{ye_note("המשמעות לגבי ויתור", "<p>מי שמוותרת על קצבה חלקית מפסידה גם את הפטור מביטוח בריאות על ההכנסה מעבודה, ולא רק את הקצבה. אצל אישה נשואה שבעלה מבוטח, החיסכון יכול להגיע לכמה מאות שקלים בחודש.</p>")}""",
    },
    {
        "title": "דוגמאות מספריות",
        "body": f"""
{h3("דוגמה 1: ילידת 27/12/1960, ותק מלא, הכנסה גבוהה מעבודה")}
<p>גיל הפרישה שלה הוא 62 ו־4 חודשים, כלומר 27/4/2023. שנות הדחייה נספרות לפי שנת גיל:</p>
{tbl(["שנת גיל", "חודשי דחייה", "מזכה?"], [
    ["מאי 2023 עד אפריל 2024", "12", "כן, 5%"],
    ["מאי 2024 עד אפריל 2025", "12", "כן, 5%"],
    ["מאי 2025 עד אפריל 2026", "12", "כן, 5%"],
    ["מאי 2026 עד אפריל 2027", "8 עד סוף 2026", "תלוי בהכנסה השנתית ב־2027"],
])}
{tbl(["תרחיש", "תוספת", "קצבה חודשית"], [
    ["מתחילה לקבל בינואר 2027", "15%", "כ־3,171 ₪ (2,757 × 1.15)"],
    ["ממשיכה לעבוד ב־2027 עד שההכנסה השנתית עוברת את התקרה", "20%", "כ־3,308 ₪"],
    ["דחייה מקסימלית עד גיל 70 (12/2030)", "כ־35%", "כ־3,722 ₪"],
])}
{ye_note("אזהרה", "<p>אם היא מפסיקה לעבוד בתחילת 2027, ההכנסה השנתית של 2027 תהיה מתחת לתקרה. היא תקבל קצבה לכל 2027, ושנת הגיל הרביעית תיעצר ב־8 חודשים, בלי תוספת.</p>", icon="alert")}

{h3("דוגמה 2: גבר בן 67, משכורת של 20,000 ₪, בת זוג מעל 70")}
{tbl(["תקרה", "עודף", "הפחתה (60%)", "קצבה"], [
    ["יחיד: 10,113 ₪", "9,887 ₪", "5,932 ₪", "0"],
    ["זוג: 13,484 ₪", "6,516 ₪", "3,910 ₪", "0"],
])}
<p>הוא לא מקבל קצבה מגיל 67 עד 70. ההפסד: 36 × 2,757 = כ־99,250 ₪. מגיל 70 הוא מקבל תוספת של 15%: כ־3,171 ₪ לחודש, כלומר 414 ₪ יותר. ההפסד חוזר אחרי כ־20 שנה, בגיל 90 בערך.</p>
{tbl(["גיל פטירה", "הוא (מגיל 70)", "אילו קיבל מגיל 67", "הפרש"], [
    ["80", "380,520 ₪", "430,092 ₪", "מפסיד כ־49,600 ₪"],
    ["85", "570,780 ₪", "595,512 ₪", "מפסיד כ־24,700 ₪"],
    ["90", "761,040 ₪", "760,932 ₪", "בערך מתאזן"],
    ["95", "951,300 ₪", "926,352 ₪", "מרוויח כ־24,900 ₪"],
])}
{ye_todo_t("מסקנה", "אין לו בחירה, כי הקצבה נחסמת. אם יוריד את ההכנסה לתקרה, יוותר על כ־9,900 ₪ של שכר כדי לקבל 2,757 ₪ של קצבה. כדאי לו להמשיך לעבוד.")}

{h3("דוגמה 3: אישה בגיל הפרישה, משכורת של 13,000 ₪")}
{tbl(["הבעל", "עונה להגדרה?", "התקרה שלה", "הקצבה שלה"], [
    ["בן 71", f"כן, מלאו לו 70 (סעיף {S('247(3)(א)')})", "13,484 ₪", "2,757 ₪ (מלאה)"],
    ["בן 68, פנסיה של 40,000 ₪", "לא, הכנסתו מעל כ־7,848 ₪", "10,113 ₪", "1,025 ₪ (חלקית)"],
    ["בן 68, הכנסה עד כ־7,848 ₪", "כן", "13,484 ₪", "2,757 ₪ (מלאה)"],
])}
<p>כשהבעל עם הפנסיה של 40,000 ₪ יגיע לגיל 70, הוא יעמוד בהגדרה מכוח הגיל. מאותו רגע תחול עליה תקרת הזוג, והיא תתחיל לקבל קצבה מלאה.</p>

{h3("דוגמה 4: עצמאית בגיל הפרישה, תקרת יחיד, האם לוותר על קצבה חלקית?")}
<p><strong>הנחות:</strong> אישה נשואה שבעלה מבוטח, ובעלה בן 68 שאינו עונה להגדרה, ולכן חלה עליה תקרת יחיד. ותק מלא (2,757 ₪). כל שנת ויתור מוסיפה 5% × 2,757 = כ־138 ₪ לחודש מגיל 70 ועד סוף חייה.</p>
<p><strong>שלב א:</strong> הקצבה החלקית, וכמה היא מקבלת בפועל כולל החיסכון בביטוח בריאות</p>
{tbl(["הכנסה חודשית", "עודף", "הפחתה", "קצבה חלקית", "חיסכון בביטוח בריאות", "שווי חודשי כולל"], [
    ["10,200 ₪", "87", "52", "2,705 ₪", "כ־378 ₪", "כ־3,083 ₪"],
    ["10,500 ₪", "387", "232", "2,525 ₪", "כ־393 ₪", "כ־2,918 ₪"],
    ["11,000 ₪", "887", "532", "2,225 ₪", "כ־419 ₪", "כ־2,644 ₪"],
    ["12,000 ₪", "1,887", "1,132", "1,625 ₪", "כ־471 ₪", "כ־2,096 ₪"],
    ["13,000 ₪", "2,887", "1,732", "1,025 ₪", "כ־523 ₪", "כ־1,548 ₪"],
    ["14,000 ₪", "3,887", "2,332", "425 ₪", "כ־574 ₪", "כ־999 ₪"],
], "ye-table--wide")}
<p><strong>שלב ב: גיל האיזון.</strong> זה הגיל שממנו הוויתור מתחיל להשתלם. אם היא חיה אחריו, הוויתור עדיף.</p>
{tbl(["הכנסה", "גיל איזון: רק הקצבה", "גיל איזון: כולל ביטוח בריאות", "המלצה"], [
    ["10,200 ₪", "כ־89.6", "כ־92", "לקחת את הקצבה"],
    ["10,500 ₪", "כ־88.3", "כ־91", "לקחת את הקצבה"],
    ["11,000 ₪", "כ־86", "כ־89", "לקחת את הקצבה"],
    ["12,000 ₪", "כ־82", "כ־85", "גבולי: תלוי בבריאות ובצורך בכסף"],
    ["13,000 ₪", "כ־77.4", "כ־81", "נוטה לוויתור"],
    ["14,000 ₪", "כ־73", "כ־77", "לוותר"],
], "ye-table--wide")}
{callout("איך מחשבים את גיל האיזון", "<p>מכפילים את השווי החודשי ב־12 ומחלקים ב־138. התוצאה היא מספר החודשים מגיל 70 עד שהוויתור מחזיר את עצמו.</p>")}
{ye_note("כלל אצבע", "<p>גיל האיזון זהה, בין אם מוותרים שנה אחת ובין אם שבע שנים. ככל שההכנסה גבוהה יותר, הקצבה החלקית קטנה יותר והוויתור משתלם מוקדם יותר.</p>")}
{ye_todo_t("מסקנה", "עד 11,000 ₪ כדאי לקחת את הקצבה החלקית. ב־12,000 ₪ ההחלטה אישית. מ־13,000 ₪ ומעלה הוויתור הולך ומשתלם.")}""",
    },
    {
        "title": "מקורות חוקיים",
        "body": tbl(["מקור", "נושא"], [
            ["חוק הביטוח הלאומי [נוסח משולב], התשנ\"ה–1995, סעיף 1", "הגדרות: גיל הפרישה, שנת מס"],
            ["סעיף 2", "עדכון הסכום הבסיסי"],
            ["סעיף 238", "\"הכנסה\" כפי שקבע השר"],
            ["סעיף 244", "קצבה בסיסית, תוספת לבן זוג"],
            ["סעיף 245 ולוח ט'1", "מבחן הכנסות, הכנסה מרבית, קצבה חלקית (60%)"],
            [f"סעיף {S('247(3)')} ולוח ט', פרט 1", "הגדרת בן זוג"],
            ["סעיף 248", "תוספת ותק"],
            ["סעיף 249", "תוספת דחייה, כלל 9 החודשים, ויתור"],
            ["תקנות הביטוח הלאומי (קביעת הכנסה בביטוח זיקנה ושאירים), התשל\"ז–1976, תקנה 1", "הגדרת הכנסה: מקורות לפי סעיף 2 לפקודת מס הכנסה"],
            [f"פקודת מס הכנסה, סעיף {S('2(5)')}", "קצבה (פנסיה) כמקור הכנסה"],
            ["חוק גיל פרישה, התשס\"ד–2004", "גיל הפרישה לגברים ולנשים"],
            ["חוק ביטוח בריאות ממלכתי, התשנ\"ד–1994", "דמי ביטוח בריאות"],
            ["עב\"ל 34107-04-21 מיאסניק נ' המוסד לביטוח לאומי (1.6.2022)", "שנת מס לקצבה, שנת גיל לדחייה"],
        ]),
    },
]


def oap_page():
    p = "../"
    sections = "".join(
        f"""
      <section class="ye-section fade-up" aria-labelledby="oap-{k + 1}">
        <p class="ye-section__num" aria-hidden="true">{k + 1:02d}</p>
        <h2 class="h4" id="oap-{k + 1}">{s['title']}</h2>
        <div class="ye-section__body">{s['body']}
        </div>
      </section>"""
        for k, s in enumerate(OAP))
    return f"""{head(p, f"{OAP_TITLE} | {FIRM_FULL}", OAP_DESC, url=f"{SITE_URL}{OAP_SLUG}/")}
{header(p)}
<main id="main">
  <section class="page-hero">
    <div class="container">
      {back_top(p)}
      <p class="tags fade-up"><span>ביטוח לאומי</span><i></i><span>לפי סכומי 2026</span></p>
      <h1 class="h2 split">{OAP_TITLE}</h1>
      {page_dates("2026-12-10", "2026-12-10")}
      <p class="page-hero__lead fade-up" style="--d:300ms">ריכוז כללים, עקרונות, מקורות חוקיים ודוגמאות מספריות</p>
    </div>
  </section>
  <article class="article ye">
    <div class="article__inner">
      <div class="ye-note fade-up"><p class="ye-note__title">הערה כללית</p><p>הסכומים בשקלים הם הסכומים שפרסם המוסד לביטוח לאומי לינואר 2026. השיעורים והכללים (60%, 5%, 9 חודשים וכדומה) קבועים בחוק. החישובים הם להמחשה, נומינליים, בלי היוון, בלי מס ובלי עדכוני מדד עתידיים. אין במסמך ייעוץ פיננסי או משפטי, והחישוב המחייב נעשה בביטוח לאומי.</p></div>{sections}
      <p class="article__note fade-up">המידע כללי ואינו מהווה ייעוץ. החישוב המחייב נעשה בביטוח לאומי. הסכומים מתעדכנים בינואר 2027.</p>
      <div class="article__cta fade-up">
        <p class="h5">רוצים לבדוק מה מגיע לכם מביטוח לאומי?</p>
        <div class="article__cta-actions"><a class="btn btn--outline" href="{p}">חזרה לדף הראשי</a><a class="btn btn--dark" href="{TEL}">יצירת קשר</a>{WA_BTN}</div>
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
{ANALYTICS}
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Exempt dealer (עוסק פטור) 2026 guide — linked from "עוסק פטור" in the hero list.
# Text as supplied by the firm; layout matches the year-end page (stacked cards).
# ---------------------------------------------------------------------------
OSEK_TITLE = "עוסק פטור בשנת 2026: המדריך המלא"
OSEK_DESC = "עוסק פטור בשנת 2026: תקרת המחזור, מי יכול להירשם, איך פותחים תיק, קבלות, הוצאות, מס הכנסה וביטוח לאומי, ומה עושים כשמתקרבים לתקרה."

OSEK_TLDR = ye_bullets([
    "<strong>תקרת מחזור לשנת 2026:</strong> 122,833 ₪, לפני הוצאות.",
    "<strong>הפטור הוא רק ממע״מ.</strong> מס הכנסה וביטוח לאומי משלמים.",
    "<strong>על כל תשלום מוציאים קבלה</strong>, כבר מהתשלום הראשון.",
    "<strong>הצהרה שנתית למע״מ</strong> עד 31 בינואר.",
    "<strong>ב־120,000 ₪ בערך</strong> מתחילים להיערך למעבר לעוסק מורשה.",
])

OSEK = [
    {
        "title": "ממה עוסק פטור פטור?",
        "body": f"""
<p>הפטור הוא ממע״מ. עוסק פטור לא גובה מע״מ מהלקוחות, לא מוציא חשבוניות מס, ולא יכול לקזז את המע״מ ששילם על הוצאות העסק. במקום דיווחים תקופתיים למע״מ, הוא מגיש הצהרה שנתית על המחזור. ניהול הספרים, הדיווח למס הכנסה והתשלום לביטוח לאומי נקבעים לפי הכללים שחלים על העסק.</p>
<h3 class="h6">עוסק פטור מול עוסק מורשה במע״מ</h3>
{tbl(["", "עוסק פטור", "עוסק מורשה"], [
    ["גובה מע״מ מהלקוחות", "לא", "כן, 18%"],
    ["מוציא חשבונית מס", "לא", "כן"],
    ["מקזז מע״מ על הוצאות", "לא", "כן"],
    ["דיווח למע״מ", "הצהרה שנתית", "דיווחים תקופתיים"],
])}""",
    },
    {
        "title": "מי יכול להירשם כעוסק פטור?",
        "body": f"""
{ye_bullets(["<strong>מחזור עסקאות שנתי עד 122,833 ₪.</strong> בודקים את המחזור <strong>לפני הוצאות</strong>. משכורת כשכיר לא נכללת במחזור.", "<strong>סוג עיסוק שמאפשר רישום כעוסק פטור.</strong> תקנה 13 לתקנות מע״מ מחייבת בעלי מקצוע מסוימים להירשם כעוסקים מורשים, גם כשהמחזור נמוך. בין היתר: עורכי דין, רואי חשבון, מהנדסים, אדריכלים, רופאים, רופאי שיניים, וטרינרים, מתווכי מקרקעין וסוחרי רכב."])}
<div class="ye-example"><p class="ye-example__title">דוגמה</p>
{tbl(["מחזור", "הוצאות", "רווח"], [["90,000 ₪", "20,000 ₪", "70,000 ₪"]], "ye-table--labels")}
<p>הסכום שקובע אם אפשר להירשם כעוסק פטור הוא <strong>המחזור, 90,000 ₪</strong>, ולא הרווח.</p></div>""",
    },
    {
        "title": "מתי זה משתלם?",
        "body": f"""
{tbl(["מאפיין העסק", "מה כדאי להביא בחשבון"], [
    ["רוב הלקוחות פרטיים", "הם משלמים את המחיר הסופי. הפטור ממע״מ יכול לתת לעסק יותר גמישות בקביעת המחיר."],
    ["רוב הלקוחות עסקים שמקזזים מע״מ", "היתרון במחיר בדרך כלל קטן יותר, כי הלקוחות יכולים לקזז את המע״מ מחשבונית מס של עוסק מורשה, בכפוף לכללים."],
    ["רכישות גדולות של ציוד, מלאי או שירותים", "המע״מ על הרכישות נשאר חלק מהעלות. כדאי להביא אותו בחשבון כבר בתקציב הפתיחה."],
])}
{ye_note("חשוב לדעת", "<p>אין תשובה אחת לכולם. כדאי לבדוק איתנו לפני הרישום.</p>")}""",
    },
    {
        "title": "איך פותחים תיק?",
        "body": """
<ol class="ye-steps"><li><span><strong>מע״מ ומס הכנסה:</strong> בקשה מקוונת אחת פותחת את שני התיקים. מי שמעסיק עובדים, או שוכר נכס לצורך הפעילות, בודק אם צריך גם תיק ניכויים.</span></li><li><span><strong>ביטוח לאומי:</strong> אפשר להעביר את הפרטים כחלק מהפתיחה המקוונת. מוודאים שהרישום הושלם, ושההכנסה הצפויה והיקף העבודה תואמים את הפעילות בפועל.</span></li><li><span><strong>הפקת מסמכים:</strong> לפני התשלום הראשון מתארגנים עם תוכנה להפקת קבלות, או עם פנקס קבלות ידני.</span></li></ol>""",
    },
    {
        "title": "מה שולחים ללקוח?",
        "body": f"""
{ye_bullets(["<strong>לפני התשלום:</strong> חשבון עסקה או דרישת תשלום.", "<strong>כשהתשלום מתקבל:</strong> קבלה. זה חל על כל אמצעי תשלום: העברה בנקאית, אשראי, ביט או שיק דחוי. אם הלקוח משלם בכמה תשלומים, מתעדים כל תשלום ביום שהוא מתקבל."])}""",
    },
    {
        "title": "איך מטפלים בהוצאות?",
        "body": f"""
<p>שומרים לאורך השנה, בצורה מסודרת, את חשבוניות הספקים ואת אסמכתאות התשלום. לצורכי מס הכנסה, אופן חישוב ההוצאות תלוי במסלול הדיווח:</p>
{ye_bullets(["<strong>המסלול הרגיל:</strong> ההוצאות המוכרות בפועל מקטינות את הרווח החייב במס.", "<strong>מסלול בעל עסק זעיר:</strong> מי שרשום במסלול ועומד בתנאיו, מנכה <strong>30% מהמחזור</strong> כהוצאות. הזכאות נבדקת בנפרד מהרישום כעוסק פטור במע״מ."])}
<div class="ye-example"><p class="ye-example__title">דוגמה</p>
{tbl(["מחזור", "ניכוי 30%", "הכנסה לאחר הניכוי"], [["100,000 ₪", "30,000 ₪", "<strong>70,000 ₪</strong>"]], "ye-table--labels")}
<p>לפני ניכויים וזיכויים נוספים, ככל שחלים.</p></div>""",
    },
    {
        "title": "איך מחשבים מס הכנסה וביטוח לאומי?",
        "body": f"""
{ye_bullets(["<strong>מס הכנסה:</strong> החישוב מביא בחשבון את ההכנסה החייבת מהעסק, יחד עם המשכורת והכנסות חייבות נוספות, אם יש. גובה המס תלוי גם בנקודות הזיכוי ובנתונים האישיים. בעסק עם רווח נמוך ייתכן שלא יהיה מס לתשלום.", "<strong>ביטוח לאומי:</strong> דמי הביטוח תלויים בהכנסה ובמעמד. במקרים מסוימים החישוב נעשה לפי הכנסה מזערית."])}
{ye_note("חשוב לדעת", "<p>אם הרווח משתנה משמעותית, או שמתחילים או מפסיקים לעבוד כשכירים, כדאי לבדוק אם צריך לעדכן את המקדמות.</p>")}""",
    },
    {
        "title": "רשימת בדיקה לאורך השנה",
        "body": f"""
{ye_checks(["להוציא קבלות במועד, ולנהל ספרים לפי סוג הפעילות.", "לשמור קבלות, חשבוניות ואסמכתאות. את מערכת החשבונות שומרים <strong>7 שנים מתום שנת המס, או 6 שנים מהגשת הדוח לאותה שנה, לפי המאוחר</strong>.", "לעקוב אחרי המחזור המצטבר, ולהגיש למע״מ הצהרה על מחזור השנה הקודמת, <strong>ככלל עד 31 בינואר</strong>.", "לשלם מקדמות למס הכנסה ולביטוח לאומי, לפי החיובים שנקבעו לעסק.", "להגיש דוח שנתי למס הכנסה, או דיווח מקוצר במסלול בעל עסק זעיר, לפי הזכאות וחובת הדיווח."])}""",
    },
    {
        "title": "מה עושים כשהמחזור מתקרב לתקרה?",
        "body": f"""
<p>כשהמחזור מתקרב ל־<strong>120,000 ₪</strong>, כדאי לבדוק אילו עסקאות צפויות עד סוף השנה ולהיערך מראש. אם המחזור עובר את התקרה, פונים למע״מ כדי לעדכן את הסיווג לעוסק מורשה ולברר ממתי מתחיל החיוב. שיעור המע״מ הרגיל הוא <strong>18%</strong>.</p>
<h3 class="h6">לפני המעבר</h3>
{ye_bullets(["לעבור על הצעות המחיר וההסכמים שכבר נשלחו.", "לבדוק אם המחיר שסוכם כולל מע״מ, או שאפשר להוסיף אותו.", "לעדכן את תוכנת הנהלת החשבונות, כך שתפיק חשבוניות מס ממועד המעבר."])}
{ye_todo_t("מתי כדאי לפנות אלינו?", "עדכנו אותנו כשמתקרבים לתקרת המחזור, כשההכנסות עולות משמעותית, כשמשנים תחום פעילות, או כשמתחילים או מפסיקים לעבוד כשכירים. נבדוק יחד אם צריך לעדכן את הרישום, את המקדמות או את המחירים שסוכמו עם הלקוחות.")}""",
    },
]


def osek_page():
    p = "../"
    sections = "".join(
        f"""
      <section class="ye-section fade-up" style="--i:{k}" aria-labelledby="osek-{k + 1}">
        <p class="ye-section__num" aria-hidden="true">{k + 1:02d}</p>
        <h2 class="h4" id="osek-{k + 1}">{s['title']}</h2>
        <div class="ye-section__body">{s['body']}
        </div>
      </section>"""
        for k, s in enumerate(OSEK))
    return f"""{head(p, f"{OSEK_TITLE} | {FIRM_FULL}", OSEK_DESC, url=f"{SITE_URL}{OSEK_SLUG}/")}
{header(p)}
<main id="main">
  <section class="page-hero">
    <div class="container">
      {back_top(p)}
      <p class="tags fade-up"><span>מדריך</span><i></i><span>2026</span></p>
      <h1 class="h2 split">{OSEK_TITLE}</h1>
      {page_dates("2026-12-11", "2026-12-11")}
      <p class="page-hero__lead fade-up" style="--d:300ms">פותחים עסק, או מתחילים לעבוד כעצמאים לצד המשכורת? בשנת 2026 אפשר להירשם כעוסק פטור אם מחזור העסקאות השנתי לא עולה על 122,833 ₪, וסוג העיסוק מאפשר זאת. במדריך: מה כדאי לדעת לפני פתיחת התיק, מה עושים עם התשלום הראשון, ואיך מתכוננים כשהעסק גדל.</p>
    </div>
  </section>
  <article class="article ye">
    <div class="article__inner">
      <div class="ye-tldr fade-up"><p class="ye-tldr__title">{ICONS["sparkle"]}בקצרה</p>{OSEK_TLDR}</div>
      <div class="ye-stack">{sections}
      </div>
      <p class="article__note fade-up">המידע כללי בלבד ואינו מחליף ייעוץ מקצועי אישי. הסכומים והשיעורים מתייחסים לשנת 2026.</p>
      <div class="article__cta fade-up">
        <p class="h5">פותחים עסק או מתלבטים בין פטור למורשה?</p>
        <div class="article__cta-actions"><a class="btn btn--outline" href="{p}">חזרה לדף הראשי</a><a class="btn btn--dark" href="{TEL}">יצירת קשר</a>{WA_BTN}</div>
      </div>
    </div>
  </article>
</main>
{footer(p)}"""


# ---------------------------------------------------------------------------
# Company-car benefit (שווי שימוש) guide — linked from "שווי רכב" in the hero list.
# Text and 2026 figures as supplied by the firm.
# ---------------------------------------------------------------------------
CAR_TITLE = "שווי שימוש ברכב צמוד: איך מחשבים"
CAR_DESC = "שווי שימוש ברכב צמוד בשנת המס 2026: איך מחשבים, תקרת המחיר, הפחתות לרכב היברידי, פלאג־אין וחשמלי, וההשפעה על השכר."
CAR_CALC = "https://www.gov.il/he/service/itc-mm_usecar10"

CAR = [
    {
        "title": "מה זה שווי שימוש?",
        "body": "\n<p>שווי השימוש הוא הסכום שנזקף בתלוש בגין הרכב הצמוד. הוא מתווסף לשכר לצורך חישוב המס ודמי הביטוח.</p>",
    },
    {
        "title": "איך מחשבים?",
        "body": f"""
<p>לרכב שנרשם לראשונה מ־1 בינואר 2010, שווי השימוש החודשי מחושב לפי <strong>2.48% מהמחיר המתואם לצרכן</strong>, המבוסס על מחיר הרכב כשהיה חדש. לדוגמה, במחיר מתואם של 100,000 ₪, שווי השימוש החודשי הוא <strong>2,480 ₪</strong> לפני הפחתות. לרכב שנרשם לפני מועד זה חלות טבלאות לפי קבוצות מחיר. את השווי לדגם מסוים אפשר לבדוק לפי הפרטים ברישיון הרכב.</p>
<p><a class="ye-link" href="{CAR_CALC}" target="_blank" rel="noopener">מחשבון שווי שימוש של רשות המסים ↗</a></p>""",
    },
    {
        "title": "תקרת המחיר לשנת 2026",
        "body": "\n<p>תקרת המחיר המתואם לצרכן היא <strong>596,860 ₪</strong>. ברכב שמחירו מעל התקרה, החישוב מוגבל לכ־<strong>14,802 ₪ לחודש</strong> לפני הפחתות.</p>",
    },
    {
        "title": "הפחתות לפי סוג ההנעה",
        "body": f"""
{tbl(["סוג הרכב", "הפחתה חודשית משווי השימוש"], [
    ["היברידי", "580 ₪"],
    ["פלאג־אין היברידי", "1,150 ₪"],
    ["חשמלי", "1,380 ₪"],
    ["היברידי מתון (Mild Hybrid)", "ללא הפחתה"],
], "ye-table--amount")}
<p>ההפחתות נקבעו בהוראת שעה עד <strong>31 בדצמבר 2028</strong>. ברכב חשמלי, ההפחתה של 1,380 ₪ לחודש מקטינה את הסכום שנזקף לשכר החייב ב־<strong>16,560 ₪</strong> על פני 12 חודשים. החיסכון בפועל תלוי בשיעורי המס ודמי הביטוח של העובד.</p>""",
    },
    {
        "title": "איך זה משפיע על השכר?",
        "body": f"""
{ye_bullets(["<strong>לעובד:</strong> שווי השימוש מגדיל את השכר החייב. ההשפעה על הנטו תלויה במדרגות המס ובדמי הביטוח החלים עליו.", "<strong>למעסיק:</strong> הזקיפה עשויה להגדיל את חלק המעסיק בדמי הביטוח הלאומי, בהתאם לכללי החיוב ולתקרה. ההכרה בהוצאות הרכב כפופה לכללי ניכוי הוצאות רכב."])}""",
    },
    {
        "title": "שווי רכב בתלוש: זה לא המס",
        "body": f"""
<p>אם בתלוש מופיע שווי רכב של <strong>3,000 ₪</strong> ושיעור מס ההכנסה השולי שלכם הוא <strong>31%</strong>, תוספת מס ההכנסה תהיה <strong>930 ₪ בחודש</strong>, בהנחה שכל הסכום נמצא באותה מדרגת מס. על הנטו עשויים להשפיע גם דמי הביטוח הלאומי ודמי ביטוח הבריאות.</p>
{ye_todo_t("לפני שבוחרים רכב צמוד", "בדקו במחשבון רשות המסים את שווי השימוש של הדגם ובקשו סימולציית תלוש כדי לראות את ההשפעה על הנטו. נשמח לעזור בחישוב.")}""",
    },
]


def car_page():
    p = "../"
    sections = "".join(
        f"""
      <section class="ye-section fade-up" style="--i:{k}" aria-labelledby="car-{k + 1}">
        <p class="ye-section__num" aria-hidden="true">{k + 1:02d}</p>
        <h2 class="h4" id="car-{k + 1}">{s['title']}</h2>
        <div class="ye-section__body">{s['body']}
        </div>
      </section>"""
        for k, s in enumerate(CAR))
    return f"""{head(p, f"{CAR_TITLE} | {FIRM_FULL}", CAR_DESC, url=f"{SITE_URL}{CAR_SLUG}/")}
{header(p)}
<main id="main">
  <section class="page-hero">
    <div class="container">
      {back_top(p)}
      <p class="tags fade-up"><span>מדריך</span><i></i><span>שנת המס 2026</span></p>
      <h1 class="h2 split">{CAR_TITLE}</h1>
      {page_dates("2026-12-11", "2026-12-11")}
      <p class="page-hero__lead fade-up" style="--d:300ms">קיבלתם רכב צמוד מהעבודה? רכב שהמעסיק מעמיד לרשותכם נחשב להטבה בשכר. שווי ההטבה מתווסף לשכר החייב בתלוש, ועשוי להגדיל את מס ההכנסה, דמי הביטוח הלאומי ודמי ביטוח הבריאות.</p>
    </div>
  </section>
  <article class="article ye">
    <div class="article__inner">
      <div class="ye-stack">{sections}
      </div>
      <p class="article__note fade-up">הנתונים לשנת המס 2026. המידע כללי ואינו מחליף ייעוץ מקצועי.</p>
      <div class="article__cta fade-up">
        <p class="h5">רוצים לבדוק כמה עולה לכם הרכב הצמוד?</p>
        <div class="article__cta-actions"><a class="btn btn--outline" href="{p}">חזרה לדף הראשי</a><a class="btn btn--dark" href="{TEL}">יצירת קשר</a>{WA_BTN}</div>
      </div>
    </div>
  </article>
</main>
{footer(p)}"""


# ---------------------------------------------------------------------------
# Rental-income tax guide — listed on the special-topics page.
# Condensed from the firm's own analysis; 2026 figures as supplied by the firm.
# ---------------------------------------------------------------------------
RENT_TITLE = "מיסוי הכנסות מדמי שכירות: איך בוחרים מסלול"
RENT_DESC = "מיסוי דמי שכירות בשנת המס 2026: פטור, 10% או מס שולי, תקרת הפטור, גיל 60, בית אבות, ריבוי דירות ושש דוגמאות מחושבות."

RENT_TLDR = ye_bullets([
    "<strong>תקרת הפטור אחת לכל הדירות:</strong> 5,654 ₪ לחודש ב־2025 וב־2026, מול סך דמי השכירות למגורים של התא המשפחתי. מעל התקרה הפטור נשחק שקל מול שקל, ומתאפס ב־11,308 ₪.",
    "<strong>10% מתאים לרוב הדירות שאין בהן הוצאות גבוהות</strong>, ולמי שמתחת לגיל 60, כי המסלול הרגיל שלו מתחיל ב־31%.",
    "<strong>המסלול הרגיל עדיף</strong> כשיש הוצאות כבדות (ריבית, פחת), כשמלאו לנישום 60 והכנסותיו האחרות נמוכות, או בנכס מסחרי ששימש את עסקו 10 שנים.",
    "<strong>בית אבות ושכירות חלופית:</strong> סעיף 122(ו) וסעיף 9(25) יכולים להוריד את המס כמעט לאפס.",
    "<strong>ריבוי דירות:</strong> מעבר ל־5 דירות עולה שאלת הסיווג כעסק, שמבטל את הפטור ואת ה־10%.",
])

RENT = [
    {
        "title": "המסלולים ומגבלותיהם",
        "body": f"""
<p>בכל דירת מגורים בוחרים מסלול לשנה כולה, ואפשר לבחור מסלול שונה לכל דירה. לנכס מסחרי ולפעילות עסקית יש מסלול אחד בלבד.</p>
{tbl(["מסלול", "מה ממוסה", "מגבלות עיקריות"], [
    ["פטור מלא", "כלום, כשסך השכירות למגורים עד 5,654 ₪ בחודש", "השכירות למגורים, המשכיר והשוכר יחידים, לא במסגרת עסק"],
    ["פטור חלקי", "היתרה מעל הפטור שנשחק, במס שולי, אחרי ניכוי חלק יחסי מההוצאות והפחת", "אי אפשר להחיל 10% על היתרה באותה דירה"],
    ["10% (סעיף 122)", "כל השכירות ברוטו, בלי הוצאות, פחת ונקודות זיכוי", "משלמים עד 30 בינואר של השנה הבאה; הפחת מנוכה רעיונית במס שבח"],
    ["רגיל (מס שולי)", "השכירות פחות הוצאות ופחת, במדרגות", "מתחת לגיל 60 מתחיל ב־31%; נערם מעל ההכנסות האחרות"],
    ["122(ו): שוכר־משכיר", "10% על השכירות פחות דמי השכירות שהנישום משלם", "דירה יחידה; ניכוי עד 90,000 ₪ בשנה ועד הכנסת השכירות"],
    ["122(ו): בית אבות", "10% על השכירות פחות התשלום למוסד", "גיל 60 ומעלה, דירה יחידה, ניכוי עד 90,000 ₪ בשנה"],
    ["9(25): בית אבות", "היתרה שמעל מחצית התשלום השנתי למוסד", "קשיש, הדירה שבה גר לפני המעבר, מוסד שעומד בהגדרה"],
    ["נכס מסחרי", "השכירות פחות הוצאות ופחת, במדרגות", "אין פטור ואין 10%; נכס ששימש את עסק הבעלים 10 שנים נחשב יגיעה אישית"],
    ["פעילות עסקית", "הכנסה מעסק, במדרגות היגיעה האישית", "אין פטור ואין 10%; ביטוח לאומי כעצמאי; ייתכן מע״מ"],
])}""",
    },
    {
        "title": "שלושה כללים שקובעים את רוב התוצאות",
        "body": f"""
{ye_bullets([
    "<strong>תקרת הפטור משותפת.</strong> היא נבדקת מול סך השכירות של כל דירות המגורים של התא המשפחתי, גם אלה שבמסלול 10%. לכן דירה רביעית יכולה למחוק את הפטור של הראשונה.",
    "<strong>את הפטור מחילים בדרך כלל על הדירה הזולה.</strong> כשהפטור חלקי, עדיף בדרך כלל להחיל אותו על הדירה שדמי השכירות שלה קרובים לפטור, ולשלם 10% על השאר. כך היתרה שממוסה ב־31% קטנה.",
    "<strong>גיל 60 משנה את החשבון.</strong> מי שמלאו לו 60 בשנת המס משלם במסלול הרגיל לפי המדרגות מ־10%. זה לא אומר שכל השכירות ממוסה ב־10%: ההכנסות האחרות מנצלות קודם את המדרגות הנמוכות.",
])}""",
    },
    {
        "title": "מדרגות המס",
        "body": f"""
{tbl(["מדרגה", "2025", "2026"], [
    ["10%", "עד 84,120 ₪", "עד 84,120 ₪"],
    ["14%", "עד 120,720 ₪", "עד 120,720 ₪"],
    ["20%", "עד 193,800 ₪", "עד 228,000 ₪"],
    ["31%", "עד 269,280 ₪", "עד 301,200 ₪"],
    ["35%", "עד 560,280 ₪", "עד 560,280 ₪"],
    ["47%", "מעל 560,280 ₪", "מעל 560,280 ₪"],
], "ye-table--labels")}
<p>מתחת לגיל 60, דמי שכירות במסלול הרגיל ממוסים לפחות ב־31%. נקודת זיכוי שווה 2,904 ₪ בשנה בשתי השנים.</p>
{ye_note("חשוב לדעת", "<p>מעל 721,560 ₪ חל מס יסף של 3%, ועוד 2% על הכנסה ממקורות הוניים, כולל דמי שכירות שמוסו ב־10%.</p>")}""",
    },
    {
        "title": "הכנסה פסיבית או עסק?",
        "body": f"""
<p>השאלה היא אם פעילות ההשכרה של המשכיר עצמה היא עסק, ולא אם השוכר משתמש בנכס לעסק. סיווג כעסק מבטל את הפטור ואת ה־10%, וההכנסה ממוסה במדרגות היגיעה האישית ובביטוח לאומי כעצמאי. החוק לא קובע מספר דירות: המבחן נבנה בפסיקה ובטיוטת חוזר של רשות המסים.</p>
{ye_bullets([
    "<strong>בית המשפט העליון (לשם ובירן, 2018):</strong> השכרה של 21 עד 27 נכסים היא עסק. לצד מספר הנכסים בוחנים את מכלול הנסיבות: סוג הנכסים, תקופת ההחזקה, היקף ומימון, בקיאות, ומנגנון ניהול ושיווק.",
    "<strong>טיוטת חוזר רשות המסים (2018):</strong> עד 5 דירות הכנסה פסיבית; 6 עד 9 דירות בחינה לפי הנסיבות; 10 דירות ומעלה ככלל עסק. החוזר לא פורסם בנוסח סופי, אך שומות נקבעות לפיו בפועל.",
])}
<p><strong>מה זה אומר בפועל:</strong> עד 5 דירות בלי מנגנון ניהול, ההכנסה ככלל פסיבית. בטווח של 6 עד 9 דירות, או כשיש סממנים עסקיים (חברת ניהול, השכרה קצרה, שירותים, מימון שוטף), כדאי לחשב את שני הסיווגים.</p>
{ye_note("חשוב לדעת", "<p>סיווג עסקי לא תמיד רע לנישום. למי שזכאי לפטור נכה, או שהכנסותיו האחרות נמוכות, מדרגות היגיעה האישית (מ־10%) יכולות להיות זולות מ־31%.</p>")}""",
    },
    {
        "title": "שש דוגמאות מחושבות",
        "body": f"""
<p>בכל דוגמה המס הוא התוספת השנתית בגלל השכירות, לשנת 2026, אחרי נקודות זיכוי ובלי ביטוח לאומי.</p>
{tbl(["מקרה", "המסלול הזול", "מס בשנה", "חיסכון"], [
    ["שלוש דירות, בן 46, שכר 180,000 ₪", "פטור על ג׳ וחלק מב׳, 10% על א׳", "4,511 ₪", "12,787 ₪"],
    ["אותן דירות, בן 63, פנסיה 100,000 ₪", "פטור על א׳ וחלק מב׳, 10% על ג׳", "3,917 ₪", "6,000 ₪"],
    ["הכנסה מעסק 420,000 ₪, שתי דירות", "10% על א׳, רגיל על ב׳ (הוצאות גבוהות)", "8,600 ₪", "16,450 ₪"],
    ["דירה וחנות, בן 55, שכר 150,000 ₪", "פטור מלא על הדירה, רגיל על החנות", "23,560 ₪", "14,570 ₪"],
    ["בן 78 בבית אבות, דירה יחידה", "122(ו): ניכוי 90,000 ₪ ו־10%", "600 ₪", "10,058 ₪"],
    ["שמונה דירות, בן 50, שכר 150,000 ₪", "10% על כולן, אם יסווג כהכנסה פסיבית", "43,200 ₪", "54,352 ₪"],
], "ye-table--amount")}
<p>החיסכון מחושב לעומת המסלול היקר באותו מקרה.</p>
{callout("דוגמה: שלוש דירות, משכיר מתחת לגיל 60", """<p>שכר 180,000 ₪. דירות: א׳ 3,200 ₪, ב׳ 2,400 ₪, ג׳ 1,800 ₪ לחודש, ביחד 7,400 ₪. הפטור הנותר: 2 × 5,654 − 7,400 = 3,908 ₪ לחודש.</p>
<ul class="ye-list"><li><span>ג׳ פטורה כולה (1,800 ₪). היתרה, 2,108 ₪, מנוצלת בדירה ב׳.</span></li><li><span>בדירה ב׳ נשארים 292 ₪ לחודש, 3,504 ₪ בשנה. אחרי ניכוי חלק יחסי מההוצאות והפחת נשארים 2,166 ₪, וב־31% זה 671 ₪.</span></li><li><span>דירה א׳ ב־10%: 3,840 ₪. סה״כ <strong>4,511 ₪</strong>, לעומת 8,880 ₪ ב־10% על הכול.</span></li></ul>""")}
{callout("דוגמה: מעבר לבית אבות", "<p>בן 78, פנסיה 60,000 ₪, משכיר את דירתו היחידה ב־8,000 ₪ לחודש ומשלם 96,000 ₪ בשנה לבית אבות רשוי. לפי סעיף 122(ו) מנכים 90,000 ₪ ומשלמים 10% על 6,000 ₪: <strong>600 ₪</strong> בלבד, לעומת 9,600 ₪ ב־10% על הכול. סעיף 9(25) פוטר רק מחצית מהתשלום, ולכן כאן הוא פחות משתלם.</p>")}""",
    },
    {
        "title": "נכס להשכרה בחו״ל",
        "body": f"""
<p>הכנסה מדמי שכירות על נכס מחוץ לישראל חייבת במס בישראל, ויש שתי דרכים לחשב את המס:</p>
{tbl(["", "מסלול 15%", "הכנסות פחות הוצאות"], [
    ["הבסיס למס", "כל דמי השכירות", "הרווח אחרי הוצאות"],
    ["הוצאות", "רק פחת", "כל ההוצאות הקשורות להכנסה, כולל פחת"],
    ["שיעור המס", "15%", "המס השולי שלכם"],
    ["מס ששולם בחו״ל", "לא מקוזז", "מקוזז כזיכוי"],
])}
{ye_note("איך בוחרים?", "<p>מסלול 15% פשוט לחישוב, אבל אין בו ניכוי הוצאות מלבד פחת ואין בו זיכוי על המס ששילמתם בחו״ל. כשההוצאות גבוהות, כמו ריבית משכנתא, תיקונים ודמי ניהול, או כשהמס במדינה שבה נמצא הנכס משמעותי, המסלול השני עשוי להשתלם יותר.</p>")}
{ye_todo("לרכז את ההכנסות וההוצאות של הנכס ואת האישורים על המס ששולם בחו״ל. נחשב יחד את שני המסלולים ונבחר את המשתלם.")}""",
    },
    {
        "title": "רשימת בדיקה לפני בחירת מסלול",
        "body": f"""
{ye_checks([
    "<strong>סיווג:</strong> כמה דירות, ומה אופי הניהול? 6 דירות ומעלה, או סממנים עסקיים, מחייבים חישוב בשני הסיווגים.",
    "<strong>התא המשפחתי:</strong> כל דירות המגורים של הנישום, בן הזוג והילדים עד גיל 18 נספרות לתקרת הפטור.",
    "<strong>דמי שכירות לפי חודש:</strong> הפטור נבדק כל חודש בנפרד. תקופות ללא שוכר ותקבולים מראש משנים את החישוב.",
    "<strong>הוצאות ופחת:</strong> הוצאה שוטפת מול השבחה. במסלול 10% ובפטור, הפחת מנוכה רעיונית במס שבח בעת המכירה.",
    "<strong>גיל 60:</strong> מלאו 60 בשנת המס? ההכנסות האחרות (שכר, פנסיה, עסק) קובעות איזו מדרגה נשארת לשכירות.",
    "<strong>דירה יחידה, שכירות חלופית ובית אבות:</strong> האם הדירה היא דירה יחידה לפי ההגדרה בחוק? האם המוסד עומד בהגדרה? איפה גר בן הזוג?",
    "<strong>מס יסף:</strong> בהכנסות גבוהות, בודקים את התוספת על דמי השכירות.",
    "<strong>דיווח ותשלום:</strong> במסלול 10% משלמים עד 30 בינואר של השנה הבאה, דרך המערכת המקוונת של רשות המסים. במסלול הרגיל מגישים דוח שנתי עם נספח ב׳ (טופס 1321) וחוזה השכירות.",
])}
{ye_note("אילו מסמכים לשלוח לנו", ye_bullets(["<strong>חוזה השכירות של כל נכס.</strong> אם החוזה הוארך, שלחו גם את החוזה המקורי וגם את ההארכה.", "<strong>קבלות על דמי השכירות</strong>, אם הוצאתם קבלות לשוכרים.", "<strong>אישורים על מס ששולם בחו״ל</strong>, אם יש לכם נכס מחוץ לישראל."]))}
{ye_todo_t("לפני שבוחרים מסלול", "בחירת המסלול משפיעה על המס של כל הדירות יחד. נשמח לחשב בשבילכם את השילוב המשתלם, לפי הדירות, הגיל וההכנסות האחרות שלכם.")}""",
    },
]


def rent_page():
    p = "../"
    sections = "".join(
        f"""
      <section class="ye-section fade-up" style="--i:{k}" aria-labelledby="rent-{k + 1}">
        <p class="ye-section__num" aria-hidden="true">{k + 1:02d}</p>
        <h2 class="h4" id="rent-{k + 1}">{s['title']}</h2>
        <div class="ye-section__body">{s['body']}
        </div>
      </section>"""
        for k, s in enumerate(RENT))
    return f"""{head(p, f"{RENT_TITLE} | {FIRM_FULL}", RENT_DESC, url=f"{SITE_URL}{RENT_SLUG}/")}
{header(p)}
<main id="main">
  <section class="page-hero">
    <div class="container">
      {back_top(p)}
      <p class="tags fade-up"><span>מדריך</span><i></i><span>שנת המס 2026</span></p>
      <h1 class="h2 split">{RENT_TITLE}</h1>
      {page_dates("2026-12-12", "2026-12-13")}
      <p class="page-hero__lead fade-up" style="--d:300ms">משכירים כמה דירות? לא חייבים לבחור מסלול מס אחד לכולן. אפשר לשלב פטור, 10% ומס שולי בין הדירות, ובדוגמאות שלהלן השילוב הנכון חוסך עד 9,000 ₪ בשנה לעומת "הכול ב־10%".</p>
    </div>
  </section>
  <article class="article ye">
    <div class="article__inner">
      <div class="ye-tldr fade-up"><p class="ye-tldr__title">{ICONS["sparkle"]}בקצרה</p>{RENT_TLDR}</div>
      <div class="ye-stack">{sections}
      </div>
      <p class="article__note fade-up">הסכומים חושבו על ידי המשרד לשנת המס 2026, בלי ביטוח לאומי, והם להמחשה בלבד. המידע כללי ואינו מחליף ייעוץ מקצועי.</p>
      <div class="article__cta fade-up">
        <p class="h5">רוצים לדעת איזה מסלול משתלם לכם?</p>
        <div class="article__cta-actions"><a class="btn btn--outline" href="{p}">חזרה לדף הראשי</a><a class="btn btn--dark" href="{TEL}">יצירת קשר</a>{WA_BTN}</div>
      </div>
    </div>
  </article>
</main>
{footer(p)}"""


# ---------------------------------------------------------------------------
# Small-business (בעל עסק זעיר) guide — linked from "עסק זעיר" in the hero list and the topics page.
# Facts from the Israel Tax Authority page on בעל עסק זעיר; written in the firm's own words.
# ---------------------------------------------------------------------------
ESEK_TITLE = "עסק זעיר: פחות ניירת, פחות מס, יותר שקט"
ESEK_DESC = "בעל עסק זעיר בשנת המס 2026: תקרת המחזור, ניכוי קבוע של 30%, פטור מדוח שנתי וממקדמות, מי יכול להצטרף ומתי המסלול לא משתלם."

ESEK_TLDR = ye_bullets([
    "<strong>מסלול במס הכנסה, לא במע״מ:</strong> מתאים לעוסק פטור, וגם לעוסק מורשה קטן.",
    "<strong>תקרת מחזור:</strong> עד 122,833 ₪ בשנה, כמו תקרת עוסק פטור.",
    "<strong>ניכוי קבוע של 30%</strong> מהמחזור, במקום הוצאות בפועל.",
    "<strong>בדרך כלל:</strong> פטור מדוח שנתי ומתשלום מקדמות.",
    "<strong>ההצטרפות וולונטרית</strong>, וצריך לבקש אותה מראש.",
])

ESEK = [
    {
        "title": "מה זה עסק זעיר?",
        "body": "\n<p>\"בעל עסק זעיר\" הוא מעמד במס הכנסה, ולא סוג תיק במע״מ. עוסק פטור נשאר פטור ממע״מ, ועוסק מורשה ממשיך לגבות מע״מ. מה שמשתנה הוא רק אופן חישוב מס ההכנסה: במקום לחשב את הרווח לפי הוצאות בפועל, מנכים מהמחזור 30% קבועים.</p>",
    },
    {
        "title": "מי יכול להצטרף?",
        "body": f"""
{ye_checks(["מחזור שנתי שלא עולה על 122,833 ₪.", "ההכנסה היא מיגיעה אישית, כלומר מעבודה של בעל העסק עצמו."])}
<p><strong>מי לא יכול להצטרף:</strong> מי שמעסיק עובדים, ומי שלא מנהל ספרים כנדרש.</p>
{ye_note("חשוב לדעת", "<p>מחזור שעובר את התקרה, אפילו באמצע השנה, מבטל את הזכאות לניכוי של 30% לאותה שנה.</p>")}""",
    },
    {
        "title": "כמה זה חוסך?",
        "body": f"""
<p>עסק עם מחזור של 100,000 ₪ והוצאות בפועל של 10,000 ₪. בעסק זעיר מנכים 30% מהמחזור, ובמסלול הרגיל את ההוצאות בפועל:</p>
{tbl(["", "מחזור", "ניכוי", "הכנסה חייבת"], [
    ["עסק זעיר", "100,000 ₪", "30,000 ₪", "70,000 ₪"],
    ["מסלול רגיל", "100,000 ₪", "10,000 ₪", "90,000 ₪"],
], "ye-table--labels")}
<p>בדוגמה הזו ההכנסה החייבת נמוכה ב־20,000 ₪, ולא היה צורך לאסוף אף קבלה.</p>""",
    },
    {
        "title": "מה יוצא מזה בפועל?",
        "body": f"""
{ye_bullets([
    "<strong>בלי דוח שנתי</strong>, ככלל: מגישים רק דיווח מקוצר על המחזור.",
    "<strong>בלי מקדמות</strong>, ככלל. רשות המסים רשאית לדרוש מקדמות או הצהרת הון כשהיא רואה צורך.",
    "<strong>בלי לאסוף קבלות על הוצאות</strong> לצורך מס הכנסה. את מסמכי ההכנסה ממשיכים להפיק ולשמור.",
])}""",
    },
    {
        "title": "מה צריך לעשות כדי לשמור על המעמד?",
        "body": f"""
{ye_checks([
    "להגיש בקשה להצטרפות לפני תחילת השנה, או סמוך לפתיחת העסק.",
    "לעשות <strong>תיאום מס</strong> במהלך השנה, אם יש גם משכורת.",
    "להגיש <strong>דיווח מקוצר</strong> על המחזור עד 31 במרץ של השנה שאחרי.",
    "לשלם את המס במועד. מי שלא משלם בזמן יחויב בדוח שנתי מלא.",
])}""",
    },
    {
        "title": "מתי זה לא משתלם?",
        "body": f"""
{ye_bullets([
    "<strong>ההוצאות בפועל גבוהות מ־30% מהמחזור:</strong> למשל חומרי גלם, ציוד, שכירות או רכב. במקרה כזה המסלול הרגיל זול יותר.",
    "<strong>יש הכנסות נוספות או מצב מס מורכב:</strong> הפטור מדוח שנתי עלול לגרום לפספס החזרי מס, זיכויים או קיזוזים.",
    "<strong>אחרי שיוצאים מהמסלול</strong> אי אפשר לחזור אליו למשך כמה שנים, ולכן כדאי להחליט בזהירות.",
])}
{ye_todo_t("לפני שמצטרפים", "ההחלטה אם להצטרף לעסק זעיר תלויה בגובה ההוצאות, במשכורת ובהכנסות הנוספות שלכם. נבדוק בשבילכם בכמה דקות אם המסלול חוסך לכם כסף או עולה לכם כסף, ונדאג להגיש את הבקשה ואת הדיווחים בזמן.")}""",
    },
]


def esek_page():
    p = "../"
    sections = "".join(
        f"""
      <section class="ye-section fade-up" style="--i:{k}" aria-labelledby="esek-{k + 1}">
        <p class="ye-section__num" aria-hidden="true">{k + 1:02d}</p>
        <h2 class="h4" id="esek-{k + 1}">{s['title']}</h2>
        <div class="ye-section__body">{s['body']}
        </div>
      </section>"""
        for k, s in enumerate(ESEK))
    return f"""{head(p, f"{ESEK_TITLE} | {FIRM_FULL}", ESEK_DESC, url=f"{SITE_URL}{ESEK_SLUG}/")}
{header(p)}
<main id="main">
  <section class="page-hero">
    <div class="container">
      {back_top(p)}
      <p class="tags fade-up"><span>מדריך</span><i></i><span>שנת המס 2026</span></p>
      <h1 class="h2 split">{ESEK_TITLE}</h1>
      {page_dates("2026-12-12", "2026-12-12")}
      <p class="page-hero__lead fade-up" style="--d:300ms">יש לכם עסק קטן, או הכנסה מהצד לצד המשכורת? המסלול "בעל עסק זעיר" במס הכנסה מאפשר לשלם מס רק על 70% מההכנסה, בלי לאסוף קבלות על הוצאות, ובמקרים רבים גם בלי דוח שנתי. אבל המסלול לא מתאים לכל אחד. כדאי לדעת מתי הוא משתלם, ומתי הוא דווקא עולה כסף.</p>
    </div>
  </section>
  <article class="article ye">
    <div class="article__inner">
      <div class="ye-tldr fade-up"><p class="ye-tldr__title">{ICONS["sparkle"]}בקצרה</p>{ESEK_TLDR}</div>
      <div class="ye-stack">{sections}
      </div>
      <p class="article__note fade-up">הנתונים לשנת המס 2026. המידע כללי ואינו מחליף ייעוץ מקצועי.</p>
      <div class="article__cta fade-up">
        <p class="h5">רוצים לדעת אם עסק זעיר משתלם לכם?</p>
        <div class="article__cta-actions"><a class="btn btn--outline" href="{p}">חזרה לדף הראשי</a><a class="btn btn--dark" href="{TEL}">יצירת קשר</a>{WA_BTN}</div>
      </div>
    </div>
  </article>
</main>
{footer(p)}"""


# ---------------------------------------------------------------------------
# Tax-refund guide — linked from "האם מגיע לי החזר מס?" in the hero list and the special-topics page.
# ---------------------------------------------------------------------------
REFUND_TITLE = "האם מגיע לי החזר מס?"
REFUND_DESC = "החזר מס לשכירים: באילו מקרים כדאי לבדוק זכאות, עד כמה שנים אחורה אפשר לבקש, האם ההחזר כולל ריבית ואיך בודקים."

REFUND = [
    {"title": "למה נוצר החזר?", "body": "<p>מס הכנסה מחושב על בסיס שנתי, בעוד שניכוי המס מהמשכורת מתבצע מדי חודש. כתוצאה מכך, שינויים במהלך השנה עשויים ליצור זכאות להחזר מס.</p>"},
    {"title": "באילו מקרים כדאי לבדוק זכאות להחזר מס?", "body": ye_bullets([
        "החלפת מקום עבודה במהלך השנה.",
        "תקופות אבטלה או הפסקת עבודה.",
        "עבודה אצל מספר מעסיקים.",
        "יציאה לחופשת לידה.",
        "תרומות למוסדות מוכרים לפי סעיף 46.",
        "סיום לימודים אקדמיים או מקצועיים המזכים בהטבת מס.",
        "הפקדות עצמאיות לקופות גמל ולביטוח חיים.",
        "זכאות לנקודות זיכוי שלא נוצלו.",
        "הפסדים בשוק ההון הניתנים לקיזוז.",
    ])},
    {"title": "עד כמה שנים אחורה ניתן לקבל החזר?", "body": "<p>ניתן להגיש בקשה להחזר מס עד שש שנים מתום שנת המס. בשנת 2026 ניתן לבקש החזר עבור השנים <strong dir='ltr'>2020–2025</strong>.</p>"},
    {"title": "האם ההחזר כולל ריבית?", "body": "<p>ככלל, החזר המס משולם בתוספת הפרשי הצמדה וריבית שנתית בשיעור של <strong>4%</strong>, בהתאם להוראות החוק.</p>"},
    {"title": "איך בודקים אם מגיע לכם החזר?", "body": "<p>באמצעות בדיקת טופסי 106, אישורי הכנסות, הפקדות וזכויות המס האישיות שלכם.</p>"
        + ye_note("חשוב לדעת", "<p>מומלץ לבצע חישוב מקדים לפני הגשת הבקשה, שכן הבדיקה עשויה לגלות גם חבות מס נוספת.</p>")
        + ye_todo_t("ייתכן שמגיע לכם כסף ממס הכנסה ואתם כלל לא יודעים על כך.", "משרדנו עומד לרשותכם לבדיקת זכאות להחזר מס ולהגשת הבקשה לרשות המסים.")},
]


def refund_page():
    p = "../"
    sections = "".join(
        f"""
      <section class="ye-section fade-up" style="--i:{k}" aria-labelledby="refund-{k + 1}">
        <p class="ye-section__num" aria-hidden="true">{k + 1:02d}</p>
        <h2 class="h4" id="refund-{k + 1}">{s['title']}</h2>
        <div class="ye-section__body">{s['body']}
        </div>
      </section>"""
        for k, s in enumerate(REFUND))
    return f"""{head(p, f"{REFUND_TITLE} | {FIRM_FULL}", REFUND_DESC, url=f"{SITE_URL}{REFUND_SLUG}/")}
{header(p)}
<main id="main">
  <section class="page-hero">
    <div class="container">
      {back_top(p)}
      <p class="tags fade-up"><span>מדריך</span><i></i><span>שכירים</span></p>
      <h1 class="h2 split">{REFUND_TITLE}</h1>
      {page_dates("2026-12-12", "2026-12-12")}
      <p class="page-hero__lead fade-up" style="--d:300ms">שכירים רבים משלמים מס הכנסה גבוה מכפי שהם חייבים בפועל, ואינם מודעים לכך שמגיע להם החזר כספי.</p>
    </div>
  </section>
  <article class="article ye">
    <div class="article__inner">
      <div class="ye-stack">{sections}
      </div>
      <p class="article__note fade-up">המידע כללי ואינו מחליף ייעוץ מקצועי.</p>
      <div class="article__cta fade-up">
        <p class="h5">רוצים לבדוק אם מגיע לכם החזר מס?</p>
        <div class="article__cta-actions"><a class="btn btn--outline" href="{p}">חזרה לדף הראשי</a><a class="btn btn--dark" href="{TEL}">יצירת קשר</a>{WA_BTN}</div>
      </div>
    </div>
  </article>
</main>
{footer(p)}"""


# ---------------------------------------------------------------------------
# Net-salary calculator (wizard) — listed on the special-topics page. Logic in assets/calc.js.
# ---------------------------------------------------------------------------
CALC_TITLE = "מחשבון שכר נטו 2026"
CALC_DESC = "מחשבון שכר נטו לשנת 2026: מס הכנסה עם נקודות זיכוי, ביטוח לאומי, מס בריאות, פנסיה וקרן השתלמות, וכמה חסכתם במס."




def calc_choice(name, value, label, sub="", auto=True):
    a = " data-auto" if auto else ""
    sub = f'<small>{sub}</small>' if sub else ""
    return f'<label class="calc__choice"><input type="radio" name="{name}" value="{value}" required{a}><span><strong>{label}</strong>{sub}</span></label>'


def calc_field(name, label, value="", suffix="", required=True, step="any"):
    req = " required" if required else ""
    return (f'<label class="calc__field"><span>{label}</span><span class="calc__input">'
            f'<input type="number" inputmode="decimal" min="0" step="{step}" name="{name}" value="{value}"{req}>'
            f'{f"<em>{suffix}</em>" if suffix else ""}</span></label>')


def calc_check(name, label, sub="", follow=""):
    sub = f'<small>{sub}</small>' if sub else ""
    f = f'<div class="calc__follow" data-show-if="{name}">{follow}</div>' if follow else ""
    return f'<div class="calc__checkwrap"><label class="calc__check"><input type="checkbox" name="{name}"><span><strong>{label}</strong>{sub}</span></label>{f}</div>'


def calc_page():
    p = "../"
    kids = "".join(calc_field(n, l, "0", "ילדים", required=False, step="1") for n, l in
                   [("k0", "נולדו ב-2026"), ("k12", "גיל 1–2"), ("k3", "גיל 3"), ("k45", "גיל 4–5"), ("k617", "גיל 6–17"), ("k18", "גיל 18")])
    radio = lambda n, v, l, sub="": calc_choice(n, v, l, sub, auto=False)
    details = "".join([
        calc_check("xSoldier", "חייל משוחרר או שירות לאומי", "ב-36 החודשים שאחרי השחרור",
                   f'<div class="calc__choices">{radio("soldierType", "full", "שירות מלא", "2 נקודות")}{radio("soldierType", "partial", "שירות קצר יותר", "נקודה אחת")}</div>'),
        calc_check("xDegree", "סיימתם תואר אקדמי", "בשנה שאחרי סיום הלימודים",
                   f'<div class="calc__choices">{radio("degreeType", "ba", "תואר ראשון", "נקודה אחת")}{radio("degreeType", "ma", "תואר שני", "חצי נקודה")}</div>'),
        calc_check("xReserve", "לוחמי מילואים", "לפי ימי השירות כלוחם ב-2025",
                   calc_field("reserveDays", "ימי מילואים כלוחם ב-2025", suffix="ימים", step="1")),
        calc_check("xDisabled", "ילד עם מוגבלות", "2 נקודות לכל ילד שעומד בתנאים",
                   calc_field("disabledKids", "מספר ילדים", suffix="ילדים", step="1")),
        calc_check("xOther", "נקודות זיכוי נוספות", "עולה חדש, הורה יחיד, מזונות ועוד, לפי טופס 101",
                   calc_field("otherPoints", "מספר נקודות", suffix="נקודות", step="0.25")),
        calc_check("xBonus", "בונוס או מענק החודש", "נראה כמה ממנו נשאר לכם נטו",
                   calc_field("bonus", "סכום הבונוס ברוטו", suffix="₪")),
        calc_check("xPhone", "טלפון נייד מהעבודה", "שווי של 115 ₪ נוסף לשכר"),
        calc_check("xDonation", "תרומות למוסד מוכר", "זיכוי של 35% מסכום התרומה",
                   calc_field("donation", "תרומה חודשית", suffix="₪")),
        calc_check("xSecond", "יש לכם עבודה נוספת", "חשוב לבדוק תיאום מס"),
    ])
    car_types = "".join(radio("carType", v, l, sub) for v, l, sub in
                        [("regular", "בנזין או דיזל", ""), ("hybrid", "היברידי", "הפחתה של 580 ₪"), ("plugin", "פלאג-אין", "הפחתה של 1,150 ₪"), ("electric", "חשמלי", "הפחתה של 1,380 ₪")])
    steps = [
        ("", "איך מחושב השכר שלכם?", "", f'<div class="calc__choices">{calc_choice("type", "monthly", "משכורת חודשית", "סכום קבוע בכל חודש")}{calc_choice("type", "hourly", "שכר לפי שעה", "לפי שעות עבודה")}</div>'),
        ("", "כמה אתם מרוויחים?", "הסכום ברוטו, לפני ניכויים.",
         f'<div data-show-if="type=monthly">{calc_field("monthly", "משכורת ברוטו לחודש", suffix="₪")}</div>'
         f'<div class="calc__row" data-show-if="type=hourly">{calc_field("hourly", "שכר לשעה", suffix="₪")}{calc_field("hours", "שעות בחודש", "182", "שעות")}</div>'),
        ("", "מגדר", "לצורך נקודות הזיכוי הבסיסיות: גבר 2.25, אישה 2.75.", f'<div class="calc__choices">{calc_choice("gender", "m", "גבר", "2.25 נקודות")}{calc_choice("gender", "f", "אישה", "2.75 נקודות")}</div>'),
        ("", "יש לכם ילדים?", "כמה ילדים בכל גיל, לפי הגיל שהם מגיעים אליו ב-2026. אין ילדים? השאירו 0.",
         f'<div class="calc__row calc__row--3 calc__row--kids">{kids}</div>'),
        ("", "איפה אתם גרים?", "תושבי יישוב מוטב (ספר ופריפריה) מקבלים הנחה במס. התחילו להקליד ובחרו מהרשימה, או השאירו ריק.",
         '<label class="calc__field"><span>יישוב מגורים</span><span class="calc__input calc__input--text"><input type="text" name="city" list="calc-cities" autocomplete="off" placeholder="לדוגמה: שדרות"></span></label><datalist id="calc-cities"></datalist>'
         '<p class="calc__hint">הרשימה כוללת רק יישובים מוטבים, לפי רשות המסים לשנת 2026. היישוב שלכם לא ברשימה? השאירו ריק.</p>'),
        ("", "מפרישים לפנסיה?", "", f'<div class="calc__choices">{radio("pension", "yes", "כן")}{radio("pension", "no", "לא")}</div>'
         f'<div class="calc__row calc__row--3" data-show-if="pension=yes">{calc_field("pEmp", "הפרשת עובד", "6", "%")}{calc_field("pEr", "מעסיק: תגמולים", "6.5", "%")}{calc_field("pSev", "מעסיק: פיצויים", "6", "%")}</div>'),
        ("", "יש לכם קרן השתלמות?", "", f'<div class="calc__choices">{radio("kh", "yes", "כן")}{radio("kh", "no", "לא")}</div>'
         f'<div class="calc__row" data-show-if="kh=yes">{calc_field("kEmp", "הפרשת עובד", "2.5", "%")}{calc_field("kEr", "הפרשת מעסיק", "7.5", "%")}</div>'),
        ("", "יש לכם רכב צמוד?", "",
         f'<div class="calc__choices calc__choices--3">{radio("car", "no", "לא")}{radio("car", "known", "כן, אני יודע את השווי", "מופיע בתלוש")}{radio("car", "estimate", "כן, חשבו לי שווי משוער", "לפי מחיר הרכב החדש")}</div>'
         f'<div data-show-if="car=known">{calc_field("carValue", "שווי שימוש חודשי (מופיע בתלוש)", suffix="₪")}</div>'
         f'<div class="calc__group" data-show-if="car=estimate">{calc_field("carPrice", "מחיר הרכב החדש (מחירון)", suffix="₪")}<p class="calc__label">סוג הרכב</p><div class="calc__choices calc__choices--4">{car_types}</div>'
         f'<p class="calc__hint">השווי משוער: 2.48% ממחיר הרכב, פחות ההפחתה לרכב ירוק. <a href="{p}{CAR_SLUG}/">איך מחשבים שווי שימוש?</a></p></div>'),
        ("", "חישוב מהיר או מדויק?", "אפשר לקבל תוצאה עכשיו, או להוסיף כמה פרטים שמשפיעים על המס.",
         f'<div class="calc__choices">{calc_choice("mode", "quick", "לתוצאה עכשיו", "חישוב מהיר")}{calc_choice("mode", "detailed", "להוסיף פרטים", "חייל משוחרר, תואר, מילואים, בונוס ועוד")}</div>'),
        ("mode=detailed", "מה מתאים לכם?", "סמנו את כל מה שרלוונטי, והשלימו את הפרטים.", f'<div class="calc__checks">{details}</div>'),
    ]
    step_html = "".join(
        f"""
          <fieldset class="calc__step"{f' data-step-if="{cond}"' if cond else ''} hidden><legend class="h4">{q}</legend>{f'<p class="calc__help">{h}</p>' if h else ''}{body}<p class="calc__error">נא להשלים את השאלה כדי להמשיך.</p></fieldset>"""
        for cond, q, h, body in steps)
    def line(key, label, cls=""):
        return f'<div class="calc__line{" " + cls if cls else ""}" data-row="{key}"><span>{label}</span><b data-r="{key}"></b></div>'
    legend = "".join(f'<li data-seg="{k}"><i></i>{t} <b></b></li>' for k, t in [("net", "נטו"), ("tax", "מס הכנסה"), ("ni", "ביטוח לאומי ובריאות"), ("pension", "פנסיה"), ("kh", "קרן השתלמות")])
    segs = "".join(f'<span data-seg="{k}"></span>' for k in ["net", "tax", "ni", "pension", "kh"])
    disclaimer = "החישוב לניסיון בלבד. החישוב הסופי נעשה על ידי המעסיק, לפי החוק ולפי טופס 101 שמילאתם."
    return f"""{head(p, f"{CALC_TITLE} | {FIRM_FULL}", CALC_DESC, url=f"{SITE_URL}{CALC_SLUG}/")}
{header(p)}
<main id="main">
  <section class="page-hero">
    <div class="container">
      {back_top(p)}
      <p class="tags fade-up"><span>מחשבון</span><i></i><span>שנת המס 2026</span></p>
      <h1 class="h2 split">{CALC_TITLE}</h1>
      {page_dates("2026-12-12", "2026-12-12")}
      <p class="page-hero__lead fade-up" style="--d:300ms">כמה באמת יישאר לכם מהמשכורת? עונים על כמה שאלות קצרות, ומקבלים תלוש שכר לדוגמה עם הנטו, כל הניכויים, וכמה חסכתם במס.</p>
    </div>
  </section>
  <article class="article ye">
    <div class="article__inner">
      <div class="calc" data-calc>
        <div class="calc__start fade-up">
          <span class="calc__badge">{ICONS["sparkle"]}חישוב מהיר · או מדויק יותר</span>
          <h2 class="h3">כמה יישאר לכם בנטו?</h2>
          <p>המחשבון מחשב מס הכנסה לפי מדרגות 2026 ונקודות הזיכוי שלכם (ילדים, יישוב מוטב, שירות צבאי, תואר ועוד), ביטוח לאומי ומס בריאות, הפרשות לפנסיה ולקרן השתלמות ושווי רכב, ומציג תלוש שכר לדוגמה.</p>
          <p class="calc__start-note">{ICONS["alert"]}{disclaimer}</p>
          <button type="button" class="btn btn--dark calc__go">התחל חישוב {ARROW}</button>
        </div>
        <form class="calc__wizard" hidden novalidate>
          <div class="calc__top"><span class="calc__count"></span><span class="calc__progress"><span></span></span></div>{step_html}
          <div class="calc__nav"><button type="button" class="btn btn--outline calc__back">חזרה</button><button type="submit" class="btn btn--dark calc__next">המשך</button></div>
        </form>
        <div class="calc__result" hidden aria-live="polite">
          <p class="calc__disclaimer">{ICONS["alert"]}<span><b>חישוב לניסיון בלבד.</b> החישוב הסופי נעשה על ידי המעסיק, לפי החוק ולפי טופס 101 שמילאתם.</span></p>
          <div class="calc__net">
            <p>נטו לתשלום</p>
            <p class="calc__net-sum" data-r="net"></p>
            <p class="calc__net-sub">מתוך ברוטו של <b data-r="gross"></b> · שיעור מס שולי <b data-r="marginal"></b></p>
            <div class="calc__bar">{segs}</div>
            <ul class="calc__legend">{legend}</ul>
          </div>
          <div class="slip">
            <span class="slip__stamp" aria-hidden="true">לדוגמה בלבד</span>
            <div class="slip__head">
              <div class="slip__firm"><b>שפע והצלחה בע״מ</b><span>עתיד ורוד 7, קריית שפע</span></div>
              <div class="slip__title"><b>תלוש שכר לחודש 12/2026</b><span>תלוש לדוגמה</span></div>
            </div>
            <div class="slip__emp"><span>שם העובד: <b>חיים ברווחה</b></span><span>ת.ז.: <b>123456789</b></span><span>כתובת: <b>שדרות השגשוג 12, קריית שפע</b></span></div>
            <div class="slip__cols">
              <div class="slip__col"><p class="slip__h">תשלומים</p><div class="slip__pay"></div></div>
              <div class="slip__col"><p class="slip__h">ניכויים</p><div class="slip__ded"></div>
                <div class="slip__net"><span>נטו לתשלום</span><b data-r="slipNet"></b></div></div>
            </div>
            <div class="slip__foot">
              <p><span class="slip__k">הפרשות המעסיק:</span> <span class="slip__er"></span></p>
              <p><span>נקודות זיכוי: <b data-r="points"></b></span><span>שיעור מס שולי: <b data-r="marginal"></b></span><span>הכנסה חייבת: <b data-r="slipTaxable"></b></span></p>
            </div>
          </div>
          <div class="calc__card calc__card--car" data-row="carBox" hidden>
            <h3 class="h5">כמה עולה לכם הרכב הצמוד</h3>
            {line("carValue", "שווי שימוש חודשי")}{line("carTax", "מס הכנסה על השווי")}{line("carNi", "ביטוח לאומי ומס בריאות על השווי")}{line("carCost", "העלות שלכם בחודש", "calc__line--total")}{line("carYear", "ובשנה")}
            <p class="calc__note" data-row="carStar">* השווי משוער: 2.48% ממחיר הרכב החדש, עד התקרה, פחות ההפחתה לרכב ירוק. השווי המדויק לפי הדגם נקבע במחשבון רשות המסים.</p>
          </div>
          <div class="calc__card" data-row="bonusBox" hidden>
            <h3 class="h5">הבונוס שלכם</h3>
            {line("bonus", "בונוס ברוטו")}{line("bonusNet", "נשאר לכם נטו מהבונוס", "calc__line--total")}
            <p class="calc__note">הבונוס מצטרף להכנסה של החודש, ולכן חלקו עשוי להיות במדרגת מס גבוהה יותר.</p>
          </div>
          <p class="calc__warn" data-row="secondJob" hidden>{ICONS["alert"]}<span><b>עבודה נוספת:</b> בלי תיאום מס, המעסיק השני מנכה בדרך כלל מס בשיעור מרבי. כדאי לעשות תיאום מס, ונשמח לעזור.</span></p>
          <div class="calc__card calc__card--save">
            <h3 class="h5">{ICONS["bulb"]}כמה חסכתם במס החודש</h3>
            {line("sPoints", "נקודות זיכוי")}{line("sSettle", "הנחה ליישוב מוטב")}{line("sPension", "זיכוי על ההפקדה לפנסיה")}{line("sDonation", "זיכוי על תרומות")}{line("sEmployer", "הפקדות המעסיק שפטורות ממס (משוער)")}{line("sTotal", "סך החיסכון במס", "calc__line--total")}
            <p class="calc__note" data-row="saved">בנוסף, נחסכו עבורכם החודש <b data-r="saved"></b> בפנסיה ובקרן השתלמות.</p>
            <p class="calc__note" data-row="khNote" hidden>הפקדת המעסיק לקרן ההשתלמות על השכר שמעל 15,712 ₪ (<b data-r="khTaxed"></b>) נזקפת כהכנסה וחייבת במס.</p>
          </div>
          <div class="calc__actions"><button type="button" class="btn btn--outline calc__edit">עריכת הנתונים</button><button type="button" class="btn btn--outline calc__restart">חישוב חדש</button></div>
        </div>
      </div>
      <p class="article__note fade-up">{disclaimer} החישוב הוא לשכיר תושב ישראל, לפי מדרגות המס ונתוני רשות המסים לשנת 2026 ושיעורי ביטוח לאומי לשנת 2026. הוא אינו כולל תיאום מס, זקיפות שווי אחרות, תקרות מיוחדות או הטבות שלא נשאלו עליהן, ואינו מחליף ייעוץ מקצועי.</p>
      <div class="article__cta fade-up">
        <p class="h5">רוצים לבדוק את התלוש שלכם לעומק?</p>
        <div class="article__cta-actions"><a class="btn btn--outline" href="{p}">חזרה לדף הראשי</a><a class="btn btn--dark" href="{TEL}">יצירת קשר</a>{WA_BTN}</div>
      </div>
    </div>
  </article>
  <script src="{p}assets/settlements-2026.js?v=dev" defer></script>
  <script src="{p}assets/calc.js?v=dev" defer></script>
</main>
{footer(p)}"""


# ---------------------------------------------------------------------------
# Topics — index of guide pages, linked from "סוגיות שונות" in the hero tools panel.
# ---------------------------------------------------------------------------
TOPICS_TITLE = "סוגיות שונות"
TOPICS_DESC = "מדריכים בנושאים שונים: מחשבון שכר נטו, עוסק פטור, עסק זעיר, קצבת אזרח ותיק, שווי שימוש ברכב צמוד ומיסוי הכנסות מדמי שכירות."
TOPICS = [
    (CALC_SLUG, "מחשבון שכר נטו 2026", "כמה יישאר לכם בנטו? תלוש שכר לדוגמה עם מס הכנסה, נקודות זיכוי, ביטוח לאומי, פנסיה, קרן השתלמות ושווי רכב.", "2026-12-12"),
    (REFUND_SLUG, "האם מגיע לי החזר מס?", "באילו מקרים כדאי לבדוק זכאות, עד כמה שנים אחורה אפשר לבקש והאם ההחזר כולל ריבית.", "2026-12-12"),
    (OSEK_SLUG, "עוסק פטור בשנת 2026", "מי יכול להירשם, תקרת המחזור, קבלות והוצאות, ומה עושים כשמתקרבים לתקרה.", "2026-12-11"),
    (ESEK_SLUG, "עסק זעיר", "ניכוי קבוע של 30% מהמחזור, בלי דוח שנתי ובלי מקדמות: למי זה מתאים ומתי זה לא משתלם.", "2026-12-12"),
    (OAP_SLUG, "קצבת אזרח ותיק", "גיל הזכאות, סכומי הקצבה, מבחן ההכנסות, תוספת דחייה ודוגמאות מספריות.", "2026-12-10"),
    (CAR_SLUG, "שווי שימוש ברכב צמוד", "איך מחשבים שווי שימוש, תקרת המחיר, הפחתות לרכב ירוק וההשפעה על התלוש.", "2026-12-11"),
    (RENT_SLUG, "מיסוי הכנסות מדמי שכירות", "פטור, 10% או מס שולי: איך בוחרים מסלול לכל דירה, עם שש דוגמאות מחושבות.", "2026-12-13"),
]


def topics_page():
    p = "../"
    def he(d):
        y, m, day = d.split("-")
        return f'<time datetime="{d}">{int(day)} ב{HE_MONTHS[int(m) - 1]} {y}</time>'
    cards = "".join(
        f"""
        <a class="topic-card fade-up" href="{p}{slug}/">
          <h2 class="h5">{title}</h2>
          <p>{text}</p>
          <span class="topic-card__foot"><span>עודכן: {he(upd)}</span><span class="topic-card__more">לקריאה {ARROW}</span></span>
        </a>"""
        for slug, title, text, upd in TOPICS)
    return f"""{head(p, f"{TOPICS_TITLE} | {FIRM_FULL}", TOPICS_DESC, url=f"{SITE_URL}{TOPICS_SLUG}/")}
{header(p)}
<main id="main">
  <section class="page-hero">
    <div class="container">
      {back_top(p)}
      <p class="tags fade-up"><span>מדריכים</span></p>
      <h1 class="h2 split">{TOPICS_TITLE}</h1>
      <p class="page-hero__lead fade-up" style="--d:300ms">מדריכים קצרים בנושאים שמעסיקים רבים מהלקוחות שלנו, עם סכומים ודוגמאות לשנת המס הנוכחית.</p>
    </div>
  </section>
  <article class="article ye">
    <div class="article__inner">
      <div class="topics-grid">{cards}
      </div>
      <div class="article__cta fade-up">
        <p class="h5">יש לכם שאלה בנושא אחר?</p>
        <div class="article__cta-actions"><a class="btn btn--outline" href="{p}">חזרה לדף הראשי</a><a class="btn btn--dark" href="{TEL}">יצירת קשר</a>{WA_BTN}</div>
      </div>
    </div>
  </article>
</main>
{footer(p)}"""


def write(rel, html):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")
    print("wrote", rel)


write("index.html", home())
for g in GUIDES:
    write(f"insights/{g['slug']}/index.html", guide_page(g))
write(f"{YEAR_END_SLUG}/index.html", year_end_page())
write(f"{OAP_SLUG}/index.html", oap_page())
write(f"{OSEK_SLUG}/index.html", osek_page())
write(f"{CAR_SLUG}/index.html", car_page())
write(f"{RENT_SLUG}/index.html", rent_page())
write(f"{ESEK_SLUG}/index.html", esek_page())
write(f"{REFUND_SLUG}/index.html", refund_page())
write(f"{CALC_SLUG}/index.html", calc_page())
write(f"{TOPICS_SLUG}/index.html", topics_page())
write(f"{CHECKLIST_SLUG}/index.html", checklist_page())
write("tools/print/year-end-2026.html", year_end_print_page())
write("404.html", not_found())

# Search engines: robots.txt points to the sitemap, which lists every public page.
pages = ["", *[f"insights/{g['slug']}/" for g in GUIDES], f"{YEAR_END_SLUG}/", f"{OAP_SLUG}/", f"{OSEK_SLUG}/", f"{CAR_SLUG}/", f"{RENT_SLUG}/", f"{ESEK_SLUG}/", f"{REFUND_SLUG}/", f"{CALC_SLUG}/", f"{TOPICS_SLUG}/", f"{CHECKLIST_SLUG}/"]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join(f"  <url><loc>{SITE_URL}{u}</loc></url>\n" for u in pages) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n")
