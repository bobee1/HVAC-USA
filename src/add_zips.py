import csv,json,collections,re,glob
g=json.load(open('research/data/city-geoids.json')); inv={v:k for k,v in g.items()}
rows=list(csv.DictReader(open('research/data/zcta2020-to-place-50-cities.txt'),delimiter='|'))
byc=collections.defaultdict(list)
for x in rows:
    z=x['GEOID_ZCTA5_20']; zl=int(x['AREALAND_ZCTA5_20'] or 0); part=int(x['AREALAND_PART'] or 0)
    if not z or zl==0 or part==0: continue
    byc[inv[x['GEOID_PLACE_20']]].append((z,part/zl))
NAME={'california/los-angeles':'Los Angeles','new-york/new-york':'New York City'}
report=[]
for key,geo in g.items():
    f=f'src/content/locations/{key}.html'; s=open(f).read()
    if 'id="zip-codes"' in s: s=re.sub(r'\n<h2 id="zip-codes">.*?<!--/zips-->\n','\n',s,flags=re.S)
    m=re.search(r'<h2>([^<]*?)(?: neighborhoods|Boroughs and neighborhoods)[^<]*</h2>',s)
    city=NAME.get(key) or m.group(1).strip()
    L=sorted(byc[key]); most=[z for z,p in L if p>=.5]; part=[z for z,p in L if .1<=p<.5]
    tot=len(most)+len(part)
    html=f'\n<h2 id="zip-codes">ZIP codes we serve in {city}</h2>\n'
    html+=f'<p>The city limits of {city} take in all or part of {tot} ZIP codes. These {len(most)} ZIP codes lie mostly inside {city}:</p>\n'
    html+='<p class="zip-list">'+', '.join(most)+'</p>\n'
    if part:
        html+=f'<p>{"These" if len(part)>1 else "This"} {len(part)} ZIP code{"s are" if len(part)>1 else " is"} partly inside {city} and partly in neighboring areas:</p>\n'
        html+='<p class="zip-list">'+', '.join(part)+'</p>\n'
    html+=f'<p>We built this {city} list from the U.S. Census Bureau 2020 file that matches ZIP Code Tabulation Areas to cities (place {geo}). Census ZIP areas closely follow USPS ZIP codes, but PO box-only ZIP codes are not shown. If your ZIP code is not listed, send it with your request and we will check coverage.</p>\n<!--/zips-->\n'
    i=m.end(); nxt=[j for j in (s.find('\n<h2',i), s.find('\n</div>',i)) if j!=-1]; j=min(nxt)
    s=s[:j]+html+s[j:]
    open(f,'w').write(s); report.append((key,city,len(most),len(part)))
for r in report: print(*r)
