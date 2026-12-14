#!/usr/bin/env python3
"""ComfortRoute static site generator.

Reads src/data/*.json and src/content/**/*.html (each file starts with a
<!--meta {...} --> JSON block), wraps every page in the shared layout, adds
JSON-LD schema, and writes the finished site to /site for Cloudflare Pages.

Run:  python3 src/build.py
"""
import json, os, re, shutil, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "site"

SITE = json.loads((SRC / "data/site.json").read_text())
SERVICES = json.loads((SRC / "data/services.json").read_text())
STATES = json.loads((SRC / "data/states.json").read_text())
BASE = SITE["base_url"]
BRAND = SITE["brand"]
CSS = (SRC / "assets/site.css").read_text()
CSS = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
CSS = re.sub(r"\s+", " ", CSS)
CSS = re.sub(r"\s*([{};:,>])\s*", r"\1", CSS).strip()

PHONE = SITE.get("phone_display", "").strip()
PHONE_TEL = SITE.get("phone_e164", "").strip()
HAS_PHONE = bool(PHONE and PHONE_TEL)

# ---------------------------------------------------------------- icons
ICONS = {
 "snow": '<path d="M12 2v20M4.9 6l14.2 12M19.1 6 4.9 18M9 3.5l3 2.5 3-2.5M9 20.5l3-2.5 3 2.5"/>',
 "wrench": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
 "flame": '<path d="M12 2c1 4 5 5.5 5 10a5 5 0 0 1-10 0c0-2.5 1.5-4 2.5-5 .3 2 1.2 3 2.5 3.5C11 8 11 5 12 2z"/>',
 "pump": '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="12" r="3.5"/><path d="M15 9h3M15 12h3M15 15h3"/>',
 "alert": '<path d="M12 3 2 20h20L12 3z"/><path d="M12 10v4M12 17h.01"/>',
 "swap": '<path d="M4 8h13l-3-3M20 16H7l3 3"/>',
 "split": '<rect x="2" y="5" width="20" height="8" rx="2"/><path d="M6 17c0 1.5 1 2 2 2M12 17v2M18 17c0 1.5-1 2-2 2M5 10h14"/>',
 "check": '<path d="M9 11l3 3 8-8"/><path d="M20 12v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h9"/>',
 "duct": '<path d="M3 7h12a4 4 0 0 1 4 4v10M3 13h8a2 2 0 0 1 2 2v6"/>',
 "boiler": '<rect x="6" y="2" width="12" height="16" rx="2"/><path d="M9 22v-4M15 22v-4M10 8h4M12 11v3"/>',
 "thermo": '<path d="M14 14.8V4a2 2 0 0 0-4 0v10.8a4 4 0 1 0 4 0z"/><path d="M12 9v7"/>',
 "air": '<path d="M3 8h11a3 3 0 1 0-3-3M3 12h15a3 3 0 1 1-3 3M3 16h7"/>',
 "building": '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M8 7h2M14 7h2M8 11h2M14 11h2M8 15h2M14 15h2"/>',
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 "map": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "clip": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1M9 10h6M9 14h6M9 18h3"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 "menu": '<path d="M3 6h18M3 12h18M3 18h18"/>',
}
def icon(name, cls="ic"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')

LOGO = ('<svg class="logo-mark" viewBox="0 0 40 40" width="36" height="36" aria-hidden="true">'
        '<rect width="40" height="40" rx="10" fill="#0b3a5c"/>'
        '<path d="M11 27c0-7 6-7 9-13" stroke="#f08a24" stroke-width="3.2" fill="none" stroke-linecap="round"/>'
        '<path d="M20 14c3 6 9 6 9 13" stroke="#5fb4f0" stroke-width="3.2" fill="none" stroke-linecap="round"/>'
        '<circle cx="11" cy="27" r="3" fill="#f08a24"/><circle cx="29" cy="27" r="3" fill="#5fb4f0"/>'
        '<circle cx="20" cy="13" r="3.2" fill="#fff"/></svg>')

# ---------------------------------------------------------------- helpers
def url(path):
    return BASE + path

def live_pages():
    return {p["path"] for p in PAGES}

def svc_url(s):
    return f"/services/{s['slug']}/"

def state_url(s):
    return f"/locations/{s['slug']}/"

def cta_button(cls="btn btn-primary", label=None):
    if HAS_PHONE:
        return f'<a class="{cls}" href="tel:{PHONE_TEL}">{icon("phone")}<span>{label or "Call " + PHONE}</span></a>'
    return f'<a class="{cls}" href="/contact/#request">{icon("clip")}<span>{label or "Request HVAC service"}</span></a>'

def img(name, alt, eager=False, cls="ph", sizes="(max-width: 760px) 100vw, 640px"):
    from PIL import Image
    p = SRC / f"assets/img/{name}-1280.webp"
    w, h = Image.open(p).size
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img class="{cls}" src="/assets/img/{name}-1280.webp" '
            f'srcset="/assets/img/{name}-640.webp 640w, /assets/img/{name}-1280.webp 1280w" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{html.escape(alt)}" {load}>')

CATS = [("cooling", "Cooling", "/services/cooling/"), ("heating", "Heating", "/services/heating/"),
        ("system", "Repair, replacement and maintenance", None), ("air", "Indoor air quality and controls", "/services/air-quality/"),
        ("duct", "Ductwork and ventilation", "/services/ductwork-ventilation/"), ("commercial", "Commercial HVAC", "/services/commercial/")]
CAT_BY = {c[0]: c for c in CATS}

def svc_card(s, link=True, h="h3"):
    href = svc_url(s)
    inner = f'{icon(s["icon"])}<{h}>{s["name"]}</{h}><p>{s["desc"]}</p>'
    if link and href in LIVE:
        return f'<a class="card card-link" href="{href}">{inner}</a>'
    return f'<div class="card">{inner}</div>'

def services_grid(link=True, cat=None):
    if cat:
        return '<div class="grid grid-3">' + "".join(svc_card(s, link) for s in SERVICES if s["cat"] == cat) + "</div>"
    out = ['<div class="svc-groups">']
    for key, label, hub in CATS:
        items = [s for s in SERVICES if s["cat"] == key]
        if not items:
            continue
        title = f'<a href="{hub}">{label}</a>' if hub and hub in LIVE else label
        out.append(f'<h3 class="grp-h">{title}</h3><div class="grid grid-3">' + "".join(svc_card(s, link, "h4") for s in items) + "</div>")
    out.append("</div><!--/svc-groups-->")
    return "".join(out)

CAT_INFO = {
    "cooling": ("snow", "AC repair, installation and tune-ups, ductless mini splits and swamp coolers."),
    "heating": ("flame", "Furnaces, heat pumps, boilers, radiant floors and geothermal systems."),
    "system": ("wrench", "Whole-system repair, replacement, maintenance and emergency service."),
    "air": ("air", "Air purifiers, UV lights, humidifiers, dehumidifiers, thermostats and zoning."),
    "duct": ("duct", "Duct cleaning, sealing and replacement, ERV and HRV ventilation and attic fans."),
    "commercial": ("building", "Rooftop units, maintenance plans and service for offices, shops and restaurants."),
}

def category_grid():
    cards = []
    for key, label, hub in CATS:
        ic, desc = CAT_INFO[key]
        n = sum(1 for s in SERVICES if s["cat"] == key)
        href = hub if hub and hub in LIVE else ("/services/" if "/services/" in LIVE else None)
        inner = f'{icon(ic)}<h3>{label}</h3><p>{desc}</p>'
        cards.append(f'<a class="card card-link" href="{href}">{inner}</a>' if href else f'<div class="card">{inner}</div>')
    return '<div class="grid grid-3">' + "".join(cards) + "</div>"

def states_grid(group=None):
    items = []
    for s in STATES:
        if group and s["demand"] != group:
            continue
        href = state_url(s)
        label = f'{s["name"]} <span class="abbr">{s["abbr"]}</span>'
        if href in LIVE:
            items.append(f'<li><a href="{href}">{label}</a></li>')
        else:
            items.append(f'<li><span>{label}</span></li>')
    return '<ul class="pills">' + "".join(items) + "</ul>"

def states_by_demand():
    out = []
    notes = {
        "Cooling-led": "Long, hot cooling seasons. AC repair, heat pumps and humidity control lead demand.",
        "Heating & cooling": "Real summers and real winters. Heat pumps, dual-fuel systems and twice-a-year tune-ups fit best.",
        "Heating-led": "Long heating seasons. Furnace, boiler and cold-climate heat pump work leads demand, with AC as a summer need.",
        "Varies by region": "Coast, desert and mountain zones sit in one state, so the right system changes from one city to the next.",
    }
    for g in ["Cooling-led", "Heating & cooling", "Heating-led", "Varies by region"]:
        n = sum(1 for s in STATES if s["demand"] == g)
        out.append(f'<div class="demand"><h3>{g} <span class="count">{n}</span></h3><p>{notes[g]}</p>{states_grid(g)}</div>')
    return "".join(out)

def call_band(text="Need heating or cooling help?"):
    sub = "Tell us what your system is doing and where you are, and we'll set up service with a local HVAC technician."
    return (f'<section class="band"><div class="wrap band-in"><div><h2 class="band-h">{text}</h2><p>{sub}</p></div>'
            f'{cta_button("btn btn-accent")}</div></section>')

def cta_box(text):
    return f'<aside class="cta-box"><p>{text}</p>{cta_button()}</aside>'

FORM = (SRC / "partials/form.html").read_text()

def service_auto(page):
    """Sources, last reviewed, related services and near-you pills for service pages."""
    svc = page["service"]
    sname = next(x["name"] for x in SERVICES if x["slug"] == svc)
    out = ['<div class="wrap narrow">']
    if page.get("citations"):
        lis = "".join(f'<li><a href="{u}" rel="noopener">{html.escape(n)}</a></li>' for n, u in page["citations"])
        out.append(f'<h2>Sources</h2><ul class="sources">{lis}</ul>')
    sv = next(x for x in SERVICES if x["slug"] == svc)
    hub = CAT_BY[sv["cat"]]
    if hub[2] and hub[2] in LIVE:
        out.append(f'<p>More in <a href="{hub[2]}">{hub[1].lower()} services</a>.</p>')
    out.append(f'<p class="note">Last reviewed {SITE["updated_human"]}. This guide is general information, not professional advice. See our <a href="/editorial-policy/">editorial policy</a>.</p></div>')
    rel = [x for x in SERVICES if x["slug"] in page.get("related", [])]
    cards = "".join((f'<a class="card card-link" href="{svc_url(x)}">' if svc_url(x) in LIVE else '<div class="card">') +
                    f'{icon(x["icon"])}<h3>{x["name"]}</h3><p>{x["desc"]}</p>' + ('</a>' if svc_url(x) in LIVE else '</div>') for x in rel)
    out.append(f'<section class="sec"><div class="wrap"><h2>Related HVAC services</h2><div class="grid grid-3">{cards}</div></div></section>')
    out.append(f'<section class="sec"><div class="wrap"><h2>{sname} near you</h2><p>We take {re.sub(r"\b(ac|hvac)\b", lambda m: m.group(1).upper(), sname.lower())} requests in every state. Find yours:</p>{states_grid()}</div></section>')
    return "".join(out)

def expand(body, page):
    body = re.sub(r"\{\{SERVICES_GRID:(\w+)\}\}", lambda m: services_grid(cat=m.group(1)), body)
    body = body.replace("{{SERVICES_GRID}}", services_grid())
    body = body.replace("{{CATEGORY_GRID}}", category_grid())
    body = body.replace("{{STATES_BY_DEMAND}}", states_by_demand())
    body = body.replace("{{STATES_GRID}}", states_grid())
    if "{{CITY_GUIDES}}" in body:
        by = {s["abbr"]: s["name"] for s in STATES}
        rows = "".join(f"<li><strong>{by[ab]}:</strong> " + ", ".join(f'{{{{LINK:{p}|HVAC in {n}}}}}' for n, p in CITY_INDEX[ab]) + "</li>" for ab in sorted(CITY_INDEX, key=lambda a: by[a]))
        body = body.replace("{{CITY_GUIDES}}", f'<ul class="city-guides">{rows}</ul>')
    body = body.replace("{{CALL_BUTTON}}", cta_button())
    body = body.replace("{{FORM}}", FORM)
    body = body.replace("{{BRAND}}", BRAND)
    body = body.replace("{{OWNER}}", SITE["owner"])
    body = body.replace("{{UPDATED}}", SITE["updated_human"])
    body = body.replace("{{DOMAIN}}", SITE["domain"])
    body = re.sub(r"\{\{CTA:(.+?)\}\}", lambda m: cta_box(m.group(1)), body)
    body = re.sub(r"\{\{IMG:(.+?)\|(.+?)(\|eager)?\}\}", lambda m: img(m.group(1), m.group(2), bool(m.group(3))), body)
    body = re.sub(r"\{\{ICON:(\w+)\}\}", lambda m: icon(m.group(1)), body)
    body = re.sub(r"\{\{LINK:(/[^|]*)\|(.+?)\}\}", lambda m: (f'<a href="{m.group(1)}">{m.group(2)}</a>' if m.group(1) in LIVE else m.group(2)), body)
    return body

# ---------------------------------------------------------------- schema
ORG_ID = BASE + "/#organization"
WEB_ID = BASE + "/#website"
BIZ_ID = BASE + "/#business"

def base_graph():
    org = {"@type": "Organization", "@id": ORG_ID, "name": BRAND, "url": BASE + "/",
           "logo": {"@type": "ImageObject", "url": BASE + "/assets/icons/icon-512.png", "width": 512, "height": 512},
           "publishingPrinciples": BASE + "/editorial-policy/",
           "founder": {"@type": "Person", "name": SITE["owner"]}}
    if HAS_PHONE:
        org["telephone"] = PHONE_TEL
    web = {"@type": "WebSite", "@id": WEB_ID, "url": BASE + "/", "name": BRAND, "publisher": {"@id": ORG_ID}, "inLanguage": "en-US"}
    return [org, web]

def business_node():
    catalog = []
    for s in SERVICES:
        item = {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "serviceType": s["name"]}}
        if svc_url(s) in LIVE:
            item["itemOffered"]["url"] = url(svc_url(s))
        catalog.append(item)
    biz = {"@type": "HVACBusiness", "@id": BIZ_ID, "name": BRAND, "url": BASE + "/",
           "image": BASE + "/assets/img/technician-inspecting-home-ac-unit-1280.webp",
           "description": "ComfortRoute arranges heating, ventilation and air conditioning service for homes and businesses across the United States.",
           "parentOrganization": {"@id": ORG_ID},
           "areaServed": {"@type": "Country", "name": "United States", "sameAs": "https://en.wikipedia.org/wiki/United_States"},
           "hasOfferCatalog": {"@type": "OfferCatalog", "name": "HVAC services", "itemListElement": catalog}}
    if HAS_PHONE:
        biz["telephone"] = PHONE_TEL
    return biz

def crumbs_node(page):
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"}]
    for i, (name, path) in enumerate(page.get("crumbs", []), start=2):
        items.append({"@type": "ListItem", "position": i, "name": name, "item": url(path)})
    return {"@type": "BreadcrumbList", "@id": url(page["path"]) + "#breadcrumb", "itemListElement": items}

HVAC_ENTITY = {"@type": "Thing", "name": "Heating, ventilation, and air conditioning",
               "sameAs": "https://en.wikipedia.org/wiki/Heating,_ventilation,_and_air_conditioning"}

def page_schema(page, faqs):
    g = base_graph()
    pid = url(page["path"])
    wp = {"@type": page.get("schema_type", "WebPage"), "@id": pid + "#webpage", "url": pid, "name": page["title"],
          "description": page["description"], "isPartOf": {"@id": WEB_ID}, "inLanguage": "en-US",
          "dateModified": SITE["updated"], "publisher": {"@id": ORG_ID}}
    if page["path"] == "/":
        g.append(business_node())
        wp["about"] = [{"@id": BIZ_ID}, HVAC_ENTITY]
        wp["mentions"] = [{"@type": "Thing", "name": "Air conditioning", "sameAs": "https://en.wikipedia.org/wiki/Air_conditioning"},
                          {"@type": "Thing", "name": "Furnace", "sameAs": "https://en.wikipedia.org/wiki/Furnace_(central_heating)"},
                          {"@type": "Thing", "name": "Heat pump", "sameAs": "https://en.wikipedia.org/wiki/Heat_pump"},
                          {"@type": "Country", "name": "United States", "sameAs": "https://en.wikipedia.org/wiki/United_States"}]
        wp["primaryImageOfPage"] = {"@type": "ImageObject", "url": BASE + "/assets/img/technician-inspecting-home-ac-unit-1280.webp"}
    else:
        wp["about"] = page.get("about_brand") and {"@id": ORG_ID} or HVAC_ENTITY
        wp["breadcrumb"] = {"@id": pid + "#breadcrumb"}
        g.append(crumbs_node(page))
    if page.get("schema_type") == "CollectionPage" and page.get("collection") == "services":
        wp["hasPart"] = [{"@type": "Service", "name": s["name"], **({"url": url(svc_url(s))} if svc_url(s) in LIVE else {})} for s in SERVICES]
    if page.get("schema_type") == "CollectionPage" and str(page.get("collection", "")).startswith("cat:"):
        ck = page["collection"][4:]
        wp["hasPart"] = [{"@type": "Service", "name": s["name"], **({"url": url(svc_url(s))} if svc_url(s) in LIVE else {})} for s in SERVICES if s["cat"] == ck]
        if page.get("about_entity"):
            wp["about"] = [HVAC_ENTITY, page["about_entity"]]
        if page.get("mentions"):
            wp["mentions"] = page["mentions"]
    if page.get("schema_type") == "CollectionPage" and page.get("collection") == "states":
        wp["about"] = [HVAC_ENTITY, {"@type": "Country", "name": "United States", "sameAs": "https://en.wikipedia.org/wiki/United_States"}]
    if page.get("service"):
        sv = next(x for x in SERVICES if x["slug"] == page["service"])
        g.append(business_node())
        node = {"@type": "Service", "@id": pid + "#service", "name": sv["name"], "serviceType": page.get("service_type", sv["name"]),
                "description": page["description"], "url": pid, "provider": {"@id": BIZ_ID},
                "areaServed": {"@type": "Country", "name": "United States", "sameAs": "https://en.wikipedia.org/wiki/United_States"},
                "availableChannel": {"@type": "ServiceChannel", "serviceUrl": BASE + "/contact/",
                                     **({"servicePhone": {"@type": "ContactPoint", "telephone": PHONE_TEL, "contactType": "customer service"}} if HAS_PHONE else {})}}
        g.append(node)
        wp["about"] = [{"@id": pid + "#service"}] + ([page["about_entity"]] if page.get("about_entity") else [])
        if page.get("mentions"):
            wp["mentions"] = page["mentions"]
        wp["mainEntity"] = {"@id": pid + "#service"}
    if page.get("location"):
        loc = page["location"]
        g.append(business_node())
        area = {"@type": loc["type"], "name": loc["name"], "sameAs": loc["wiki"],
                "containedInPlace": {"@type": "Country", "name": "United States"}}
        cs = next((x for x in SERVICES if x["slug"] == page.get("city_service")), None)
        g.append({"@type": "Service", "@id": pid + "#service", "name": f"{cs['name']} in {loc['name']}" if cs else f"HVAC services in {loc['name']}",
                  "serviceType": page.get("service_type", cs["name"]) if cs else "Heating, ventilation and air conditioning service", "provider": {"@id": BIZ_ID},
                  "areaServed": area, "url": pid,
                  "availableChannel": {"@type": "ServiceChannel", "serviceUrl": BASE + "/contact/"}})
        if loc.get("geo"):
            area["geo"] = {"@type": "GeoCoordinates", "latitude": loc["geo"][0], "longitude": loc["geo"][1]}
        wp["about"] = [{"@id": pid + "#service"}, HVAC_ENTITY]
        wp["mentions"] = [area] + page.get("mentions", [])
        if page.get("image"):
            wp["primaryImageOfPage"] = {"@type": "ImageObject", "url": BASE + f"/assets/img/{page['image']}-1280.webp"}
    if page.get("citations"):
        wp["citation"] = [{"@type": "CreativeWork", "name": n, "url": u} for n, u in page["citations"]]
    g.append(wp)
    if faqs:
        g.append({"@type": "FAQPage", "@id": pid + "#faq", "isPartOf": {"@id": pid + "#webpage"},
                  "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    return json.dumps({"@context": "https://schema.org", "@graph": g}, separators=(",", ":"))

def extract_faqs(body):
    faqs = []
    for m in re.finditer(r'<details class="faq"><summary>(.*?)</summary>\s*<div>(.*?)</div></details>', body, re.S):
        q = re.sub(r"<[^>]+>", "", m.group(1)).strip()
        a = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m.group(2))).strip()
        faqs.append((q, a))
    return faqs

# ---------------------------------------------------------------- layout
def nav():
    hubs = [(label, hub) for _, label, hub in CATS if hub and hub in LIVE]
    if hubs:
        svc_items = "".join(f'<li><a href="{h}">{l}</a></li>' for l, h in hubs) + '<li><a href="/services/">All HVAC services</a></li>'
    else:
        svc_items = "".join(
            f'<li><a href="{svc_url(s)}">{s["name"]}</a></li>' for s in SERVICES if svc_url(s) in LIVE)
    svc_items = svc_items or ""
    return f'''<header class="hdr"><div class="wrap hdr-in">
<a class="brand" href="/" aria-label="{BRAND} home">{LOGO}<span>{BRAND}</span></a>
<button class="nav-tog" aria-expanded="false" aria-controls="nav" aria-label="Open menu">{icon("menu")}</button>
<nav id="nav" class="nav" aria-label="Main"><ul>
<li class="has-sub"><a href="/services/">Services</a>{('<ul class="sub">' + svc_items + '</ul>') if svc_items else ''}</li>
<li><a href="/locations/">Locations</a></li>
<li><a href="/about/">About</a></li>
<li><a href="/contact/">Contact</a></li>
</ul>{cta_button("btn btn-primary btn-sm hdr-cta")}</nav>
</div></header>'''

def footer():
    links = [("/about/", "About"), ("/contact/", "Contact"), ("/services/", "Services"), ("/locations/", "Locations"),
             ("/blog/", "Blog"), ("/glossary/", "Glossary"), ("/disclaimer/", "Disclaimer"), ("/editorial-policy/", "Editorial policy"),
             ("/privacy-policy/", "Privacy policy"), ("/terms/", "Terms of use"), ("/accessibility/", "Accessibility")]
    lis = "".join(f'<li><a href="{p}">{n}</a></li>' for p, n in links if p in LIVE)
    svc = "".join(f'<li><a href="{svc_url(s)}">{s["name"]}</a></li>' for s in SERVICES if svc_url(s) in LIVE)
    svc_col = f'<div><h2 class="f-h">Services</h2><ul>{svc}</ul></div>' if svc else ""
    phone = f'<p class="f-phone"><a href="tel:{PHONE_TEL}">{icon("phone")} {PHONE}</a></p>' if HAS_PHONE else '<p class="f-phone"><a href="/contact/#request">Request HVAC service</a></p>'
    return f'''<footer class="ftr"><div class="wrap ftr-grid">
<div><a class="brand brand-ftr" href="/">{LOGO}<span>{BRAND}</span></a>
<p>HVAC repair, installation and maintenance arranged for homes and businesses in all 50 states and Washington, D.C.</p>{phone}</div>
{svc_col}
<div><h2 class="f-h">Company</h2><ul>{lis}</ul></div>
</div>
<div class="wrap f-note"><p><strong>Service note:</strong> {BRAND} arranges HVAC service through local technicians, who may be independent contractors in your area. Contractors are responsible for their own licenses, permits, insurance, pricing and workmanship. Calls may be recorded for quality and training. Information on this site is general and is not professional advice. <a href="/disclaimer/">Read the full disclaimer</a>.</p>
<p>&copy; 2026 {BRAND} &middot; {SITE["domain"]}</p></div></footer>'''

def mobile_bar():
    return f'<div class="mbar">{cta_button("btn btn-accent btn-block")}</div>'

def breadcrumb_html(page):
    if page["path"] == "/" or not page.get("crumbs"):
        return ""
    parts = ['<li><a href="/">Home</a></li>']
    for i, (name, path) in enumerate(page["crumbs"]):
        if i == len(page["crumbs"]) - 1:
            parts.append(f'<li aria-current="page">{name}</li>')
        else:
            parts.append(f'<li><a href="{path}">{name}</a></li>')
    return f'<nav class="crumbs wrap" aria-label="Breadcrumb"><ol>{"".join(parts)}</ol></nav>'

def ga_head():
    gid = SITE.get("ga4_id")
    return f'<script async src="https://www.googletagmanager.com/gtag/js?id={gid}"></script><script src="/assets/ga.js"></script>' if gid else ""


def render(page):
    body = expand(page["body"], page)
    if page.get("service"):
        body += service_auto(page)
    faqs = extract_faqs(body)
    canonical = url(page["path"])
    robots = "noindex,follow" if page.get("noindex") else "index,follow,max-image-preview:large"
    og_img = BASE + "/assets/img/og-default.jpg"
    schema = "" if page.get("noindex") else f'<script type="application/ld+json">{page_schema(page, faqs)}</script>'
    return f'''<!DOCTYPE html>
<html lang="en-US"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(page["title"])}</title>
<meta name="description" content="{html.escape(page["description"])}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#0b3a5c">
<meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{html.escape(page["title"])}"><meta property="og:description" content="{html.escape(page["description"])}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{og_img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(page["title"])}"><meta name="twitter:description" content="{html.escape(page["description"])}"><meta name="twitter:image" content="{og_img}">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" href="/assets/icons/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/icons/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<style>{CSS}</style>
{schema}
{ga_head()}
</head><body class="{page.get("body_class", "")}">
<a class="skip" href="#main">Skip to content</a>
{nav()}
{breadcrumb_html(page)}
<main id="main">{body}</main>
{call_band() if not page.get("no_band") else ""}
{footer()}
{mobile_bar()}
<script src="/assets/site.js" defer></script>
</body></html>'''

# ---------------------------------------------------------------- load pages
def load_pages():
    pages = []
    for f in sorted((SRC / "content").rglob("*.html")):
        raw = f.read_text()
        m = re.match(r"\s*<!--meta\s*(\{.*?\})\s*-->\s*(.*)", raw, re.S)
        if not m:
            raise SystemExit(f"missing meta block: {f}")
        meta = json.loads(m.group(1))
        meta["body"] = m.group(2)
        meta["src"] = str(f.relative_to(ROOT))
        pages.append(meta)
    return pages

PAGES = load_pages()
import sys as _sys
_sys.path.insert(0, str(SRC))
import gen_states
from gen_cities import city_pages, CITY_INDEX
CITY_PAGES = city_pages(STATES, SERVICES, {ab: d["region"] for ab, d in gen_states.DETAIL.items()}, skip={p["path"] for p in PAGES})
gen_states.CITY_LINKS.update(CITY_INDEX)
PAGES += gen_states.state_pages(STATES, SERVICES) + CITY_PAGES
LIVE = {p["path"] for p in PAGES}

def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)

def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(SRC / "assets/img", OUT / "assets/img")
    shutil.copytree(SRC / "assets/icons", OUT / "assets/icons")
    js = (SRC / "assets/site.js").read_text()
    write(OUT / "assets/site.js", js)
    if SITE.get("ga4_id"):
        write(OUT / "assets/ga.js", (SRC / "assets/ga.js").read_text().replace("GA_ID", SITE["ga4_id"]))
    for page in PAGES:
        out = OUT / ("404.html" if page["path"] == "/404/" else page["path"].strip("/") + "/index.html" if page["path"] != "/" else "index.html")
        write(out, render(page))
    # sitemap
    pri = lambda p: "1.0" if p == "/" else "0.9" if p.startswith("/services/") and p != "/services/" else "0.8" if p in ("/services/", "/locations/") or p.startswith("/locations/") else "0.7" if p.startswith("/blog/") else "0.4"
    urls = "".join(f"<url><loc>{url(p['path'])}</loc><lastmod>{SITE['updated']}</lastmod><priority>{pri(p['path'])}</priority></url>"
                   for p in PAGES if not p.get("noindex"))
    write(OUT / "sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    write(OUT / "robots.txt", f"User-agent: *\nAllow: /\nDisallow: /api/\n\nSitemap: {BASE}/sitemap.xml\n")
    write(OUT / "site.webmanifest", json.dumps({"name": BRAND, "short_name": BRAND, "start_url": "/", "display": "standalone",
          "background_color": "#ffffff", "theme_color": "#0b3a5c",
          "icons": [{"src": "/assets/icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
                    {"src": "/assets/icons/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=1))
    shutil.copy(SRC / "assets/icons/favicon.ico", OUT / "favicon.ico")
    shutil.copy(SRC / "assets/icons/og-default.jpg", OUT / "assets/img/og-default.jpg")
    write(OUT / "_headers", (SRC / "cf/_headers").read_text())
    write(OUT / "_redirects", (SRC / "cf/_redirects").read_text())
    print(f"built {len(PAGES)} pages -> {OUT}")

if __name__ == "__main__":
    build()
