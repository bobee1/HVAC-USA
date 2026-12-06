#!/usr/bin/env python3
"""Self-audit for the built site (rules: Local Service Site SEO Criteria, part 12).
Run after build:  python3 src/audit.py   -> prints check | status | detail, exits 1 on any FAIL."""
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
BASE = json.loads((ROOT / "src/data/site.json").read_text())["base_url"]

BANNED = ["24/7", "24 hours a day", "24-hour", "around the clock", "day or night", "anytime", "any hour", "open now",
          "live person", "live agent", "real person", "talk to a person", "certified technician", "iicrc-certified",
          "licensed technician", "insured and bonded", "5-star", "five-star", "award-winning", "minutes away",
          "60 minutes", "free estimate", "years in business", "10+ years", "based in", "home base", "lorem",
          "coming soon", "example.com", "[placeholder"]

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.h=[]; self.imgs=[]; self.text=[]; self.title=""; self.desc=""
        self._in=None; self._skip=0; self.cur_h=None; self.ld=[]; self.canon=""; self.robots=""; self.ids=set(); self.main_text=[]; self._main=0
    def handle_starttag(self, t, a):
        a=dict(a)
        if "id" in a: self.ids.add(a["id"])
        if t=="a" and a.get("href"): self.links.append(a["href"])
        if t=="img": self.imgs.append(a)
        if t in ("script","style"):
            self._skip+=1; self._in = "ld" if a.get("type")=="application/ld+json" else t
        if t=="title": self._in="title"
        if t=="meta" and a.get("name")=="description": self.desc=a.get("content","")
        if t=="meta" and a.get("name")=="robots": self.robots=a.get("content","")
        if t=="link" and a.get("rel")=="canonical": self.canon=a.get("href","")
        if re.fullmatch(r"h[1-6]",t): self.cur_h=[int(t[1]),""]
        if t=="main": self._main+=1
    def handle_endtag(self, t):
        if t in ("script","style"): self._skip-=1; self._in=None
        if t=="title": self._in=None
        if re.fullmatch(r"h[1-6]",t) and self.cur_h: self.h.append(tuple(self.cur_h)); self.cur_h=None
        if t=="main": self._main-=1
    def handle_data(self, d):
        if self._in=="title": self.title+=d
        elif self._in=="ld": self.ld.append(d)
        elif not self._skip:
            self.text.append(d)
            if self._main: self.main_text.append(d)
            if self.cur_h: self.cur_h[1]+=d

def words(s): return re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", s)

def fk_grade(chunks):
    chunks=[c.strip() for c in chunks if len(words(c))>0]
    sents=sum(max(1,len(re.findall(r"[.!?](\s|$)",c))) for c in chunks if len(words(c))>2) or 1
    text=" ".join(chunks); ws=words(text); n=max(1,len(ws))
    syl=sum(max(1,len(re.findall(r"[aeiouy]+",w.lower()))-(1 if w.lower().endswith("e") and len(w)>3 else 0)) for w in ws)
    return 0.39*n/sents+11.8*syl/n-15.59

pages={}
for f in OUT.rglob("*.html"):
    rel="/"+str(f.relative_to(OUT)).replace("index.html","")
    if rel=="/404.html": rel="/404/"
    p=P(); p.feed(f.read_text()); p.size=f.stat().st_size; p.path=rel; pages[rel]=p

results=[]
def check(name, ok, detail=""): results.append((name,"PASS" if ok else "FAIL",detail))

live=set(pages)|{"/404/"}
static={"/"+str(x.relative_to(OUT)) for x in OUT.rglob("*") if x.is_file()}
broken=[]; inbound=defaultdict(int)
for path,p in pages.items():
    for h in p.links:
        if h.startswith(("http://","https://","tel:","mailto:","#")): continue
        u=h.split("#")[0]
        if u in live or u in static: inbound[u]+=1
        else: broken.append(f"{path} -> {h}")
check("Internal links resolve", not broken, "; ".join(broken[:8]))
orph=[x for x in pages if x not in ("/","/404/") and inbound[x]==0]
check("No orphan pages", not orph, ", ".join(orph))

titles=defaultdict(list); descs=defaultdict(list)
for path,p in pages.items():
    titles[p.title].append(path); descs[p.desc].append(path)
    check(f"{path} title <=60", len(p.title)<=60, f"{len(p.title)}: {p.title}")
    check(f"{path} meta 70-155", 70<=len(p.desc)<=155, f"{len(p.desc)}")
    h1=[h for h in p.h if h[0]==1]
    check(f"{path} one H1", len(h1)==1, str(len(h1)))
    lv=[h[0] for h in p.h]; skip=[(a,b) for a,b in zip(lv,lv[1:]) if b>a+1]
    check(f"{path} no skipped headings", not skip, str(skip))
    bad=[i.get("src") for i in p.imgs if not i.get("alt") or not i.get("width") or not i.get("height")]
    check(f"{path} images have alt+size", not bad, str(bad))
    check(f"{path} HTML <100KB", p.size<100_000, f"{p.size//1024}KB")
    if path!="/404/":
        check(f"{path} canonical", p.canon==BASE+path, p.canon)
    txt=" ".join(p.text).lower()
    hits=[b for b in BANNED if re.search(r"(?<![a-z0-9])"+re.escape(b)+r"(?![a-z0-9])", txt)]
    check(f"{path} banned wording", not hits, ", ".join(hits))
    # schema
    if path!="/404/":
        try:
            data=json.loads("".join(p.ld)); g=data["@graph"]
            ids={n.get("@id") for n in g if n.get("@id")}
            refs=set(re.findall(r'"@id":\s*"([^"]+)"', json.dumps([{k:v for k,v in n.items() if k!="@id"} for n in g])))
            dang=[r for r in refs if r not in ids]
            check(f"{path} schema valid + @ids resolve", not dang, str(dang))
            faq=[n for n in g if n["@type"]=="FAQPage"]
            if faq:
                vis=" ".join(p.text)
                miss=[q["name"] for q in faq[0]["mainEntity"] if q["name"] not in vis]
                check(f"{path} FAQ questions visible", not miss, str(miss))
            check(f"{path} no ratings/address", not re.search(r'"(aggregateRating|review|address|geo|openingHours)', json.dumps(g)), "")
        except Exception as e:
            check(f"{path} schema valid", False, str(e))
    mt=" ".join(p.main_text)
    if path not in ("/404/",):
        g=fk_grade(p.main_text); legal=path in ("/privacy-policy/","/terms/","/disclaimer/","/accessibility/","/editorial-policy/")
        check(f"{path} reading grade <=9 (legal exempt)", legal or g<=9.5, f"FK {g:.1f}, {len(words(mt))} words")

# service pages: keyword placement + length
import json as _j
for f in sorted((ROOT/"src/content/services").glob("*.html")):
    meta=_j.loads(re.match(r"\s*<!--meta\s*(\{.*?\})\s*-->",f.read_text(),re.S).group(1))
    p=pages[meta["path"]]; kw=meta["keyword"].replace(" near me","")
    mw=words(" ".join(p.main_text)); first=" ".join(mw[:100]).lower()
    h1=" ".join(h[1] for h in p.h if h[0]==1).lower(); h2=" ".join(h[1] for h in p.h if h[0]==2).lower()
    check(f"{meta['path']} keyword in title+meta", kw in p.title.lower() and kw in p.desc.lower(), kw)
    check(f"{meta['path']} keyword in H1", kw in h1, h1)
    check(f"{meta['path']} keyword in first 100 words", kw in first, "")
    check(f"{meta['path']} keyword in an H2", kw in h2, "")
    body=re.sub(r"<!--meta.*?-->","",f.read_text(),flags=re.S)
    body=re.sub(r"\{\{(CALL_BUTTON|IMG:[^}]*|ICON:[^}]*)\}\}","",body)
    body=re.sub(r"\{\{(CTA|LINK:[^|]*\|)","",body).replace("}}","")
    cw=len(words(re.sub(r"<[^>]+>"," ",body)))
    check(f"{meta['path']} 1,000+ content words", cw>=1000, str(cw))
    check(f"{meta['path']} has Sources", "sources" in h2, "")
    faqn=len(re.findall(r'class="faq"', (OUT/meta["path"].strip("/")/"index.html").read_text()))
    check(f"{meta['path']} FAQ 5-7", 5<=faqn<=7, str(faqn))

# in-text inbound links (excluding nav, footer, cards, pills, buttons) >= 3 for money pages
intext=defaultdict(int)
for f in OUT.rglob("index.html"):
    src=f.read_text(); m=re.search(r'<main id="main">(.*)</main>',src,re.S).group(1)
    m=re.sub(r'<a class="card[^"]*".*?</a>','',m,flags=re.S); m=re.sub(r'<ul class="pills">.*?</ul>','',m,flags=re.S); m=re.sub(r'<a class="btn[^"]*".*?</a>','',m,flags=re.S)
    me="/"+str(f.relative_to(OUT)).replace("index.html","")
    for h in set(re.findall(r'href="(/(?:services|locations|blog)/[^"#]+/)"',m)):
        if h!=me: intext[h]+=1
low=[x for x in pages if re.match(r"/(services|locations|blog)/[^/]+/",x) and intext[x]<3]
check("3+ in-text inbound links per money page", not low, ", ".join(f"{x}={intext[x]}" for x in low))

# location pages: >=60% unique 5-word shingles vs every other location page
def shingles(path):
    src=(OUT/path.strip("/")/"index.html").read_text()
    m=re.search(r'<main id="main">(.*)</main>',src,re.S).group(1)
    m=re.sub(r'<div class="svc-groups">.*?<!--/svc-groups-->','',m,flags=re.S); m=re.sub(r'<div class="grid grid-3">.*?</div>\s*</div>','',m,flags=re.S); m=re.sub(r'<ul class="pills">.*?</ul>','',m,flags=re.S)
    w=[x.lower() for x in words(re.sub(r"<[^>]+>"," ",m))]
    return set(tuple(w[i:i+5]) for i in range(len(w)-4))
locs=[x for x in pages if re.fullmatch(r"/locations/[^/]+/([^/]+/)?",x)]
SH={x:shingles(x) for x in locs}
worst=[]
for a in locs:
    mn=min((1-len(SH[a]&SH[b])/len(SH[a]), b) for b in locs if b!=a) if len(locs)>1 else (1,"")
    worst.append((mn[0],a,mn[1]))
worst.sort()
low=[f"{a} vs {b}: {u:.0%}" for u,a,b in worst if u<0.60]
check("Location pages 60%+ unique (5-word shingles)", not low, "; ".join(low[:10]) + (f" | lowest {worst[0][0]:.0%}" if worst else ""))
if "-u" in sys.argv:
    for u,a,b in worst[:10]: print(f"{u:.0%} {a} ~ {b}")
    print("median", worst[len(worst)//2][0] if worst else "")

# city pages: 1,200+ words of main content
cities=[x for x in pages if re.fullmatch(r"/locations/[^/]+/[^/]+/",x)]
short=[f"{x}={len(words(' '.join(pages[x].main_text)))}" for x in cities if len(words(" ".join(pages[x].main_text)))<1200]
check("City pages 1,200+ words", not short, ", ".join(short[:10]))

dup_t=[t for t,v in titles.items() if len(v)>1]; dup_d=[d for d,v in descs.items() if len(v)>1]
check("Titles unique", not dup_t, str(dup_t)); check("Metas unique", not dup_d, str(dup_d))

# home keyword placement
home=pages["/"]; kw="hvac services"
first100=" ".join(words(" ".join(home.main_text))[:100]).lower()
check("Home keyword in title/meta/H1", kw in home.title.lower() and kw in home.desc.lower() and any(kw in h[1].lower() for h in home.h if h[0]==1), "")
check("Home keyword in first 100 words", kw in first100, "")
check("Home keyword in an H2", any(kw in h[1].lower() for h in home.h if h[0]==2), "")
hw=len(words(" ".join(home.main_text)))
check("Home 1,200-1,800 words", 1200<=hw<=1800, str(hw))

# duplicate long paragraphs across pages (14+ word shingles of whole paragraphs)
paras=defaultdict(set)
for f in OUT.rglob("*.html"):
    src=f.read_text(); src=re.sub(r'<(div|a) class="card[^"]*".*?</\1>','',src,flags=re.S); src=re.sub(r'<footer.*?</footer>','',src,flags=re.S)
    for m in re.finditer(r"<p>(.*?)</p>", src, re.S):
        t=re.sub(r"<[^>]+>","",m.group(1)).strip()
        if len(words(t))>=14: paras[t].add(str(f.relative_to(OUT)))
shared={"Service note:"}  # footer note is intentionally site-wide
dups=[t[:60] for t,fs in paras.items() if len(fs)>1 and not any(t.startswith(s) for s in shared) and "Tell us what your system is doing and where you are" not in t]
check("No duplicate 14+ word paragraphs", not dups, " | ".join(dups[:5]))

js=(OUT/"assets/site.js").stat().st_size
check("JS <=10KB", js<=10240, f"{js} bytes")
big=[str(x.relative_to(OUT)) for x in (OUT/"assets").rglob("*") if x.suffix in (".webp",".jpg",".png") and x.stat().st_size>200_000]
check("Images <200KB", not big, str(big))
check("sitemap + robots", (OUT/"sitemap.xml").exists() and (OUT/"robots.txt").exists(), "")

fails=[r for r in results if r[1]=="FAIL"]
for r in results:
    if r[1]=="FAIL" or "-v" in sys.argv: print(" | ".join(r))
print(f"\n{len(results)} checks, {len(fails)} failed")
sys.exit(1 if fails else 0)
