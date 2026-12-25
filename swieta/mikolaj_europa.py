"""Santa rally on 5 indices 2000-2025 (check of skarbiec.biz / Euronews 24.12.2026). python3 swieta/mikolaj_europa.py"""
import json, urllib.request, datetime as dt, statistics as st, random, math
def h(sym):
    u="https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=946684800&period2=1767225600&interval=1d"%urllib.request.quote(sym)
    d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=30).read())["chart"]["result"][0]
    return sorted((dt.datetime.utcfromtimestamp(t).date(),p) for t,p in zip(d["timestamp"],d["indicators"]["quote"][0]["close"]) if p)
for sym,nm in [("^GSPC","S&P 500"),("^GDAXI","DAX"),("^FCHI","CAC 40"),("^STOXX50E","Euro Stoxx 50"),("FTSEMIB.MI","FTSE MIB")]:
    s=h(sym); dni=[d for d,_ in s]; px=[p for _,p in s]
    rajd=[]; idx=set()
    for y in range(min(dni).year,2025+1):
        dec=[i for i,d in enumerate(dni) if d.year==y and d.month==12]; jan=[i for i,d in enumerate(dni) if d.year==y+1 and d.month==1]
        if len(dec)<5 or len(jan)<2: continue
        a,b=dec[-5]-1,jan[1]; rajd.append((y,px[b]/px[a]-1)); idx.update(range(a,b+1))
    norm=[px[i+7]/px[i]-1 for i in range(0,len(px)-7) if i not in idx]
    r=[x for _,x in rajd]; m0=st.fmean(norm)
    # t on difference vs normal mean, sd from normal windows
    t=(st.fmean(r)-m0)/(st.pstdev(norm)/math.sqrt(len(r)))
    p=math.erfc(abs(t)/math.sqrt(2))
    half=len(rajd)//2
    d1=st.fmean(r[:half])-m0; d2=st.fmean(r[half:])-m0
    print("%-14s lat %d  rajd %+.2f%%  zwykle %+.2f%%  plus %d%%  różnica %+.2f (1. poł %+.2f, 2. poł %+.2f)  p=%.3f  %s"%(nm,len(r),100*st.fmean(r),100*m0,100*sum(x>0 for x in r)/len(r),100*(st.fmean(r)-m0),100*d1,100*d2,p,
          "ZALICZONY" if p<0.01 and d1>0 and d2>0 else "nie"))
