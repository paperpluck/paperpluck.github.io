import re,time,json,urllib.request as u
def get(x):
    try:
        with u.urlopen(u.Request(x,headers={"User-Agent":"paperpluck/1.0 (personal research feed)"}),timeout=60) as r: return r.read().decode("utf8","ignore")
    except Exception as e: return f"!{type(e).__name__} {getattr(e,'code','')} {str(e)[:60]}"
c=lambda s:re.sub(r"\s+"," ",s)
b=get("https://3dvconf.github.io/2026/accepted-papers/");i=b.find('import * as d3');print("3DV",c(b[i:i+4200]))
for f in dict.fromkeys(re.findall(r'["\'`]([^"\'`]+\.(?:csv|json|tsv))',b)):
    x=f if f.startswith("http") else "https://3dvconf.github.io"+(f if f[0]=="/" else "/2026/accepted-papers/"+f);z=get(x);print("FILE",x,len(z),z[:1800])
b=get("https://3dvconf.github.io/2026/awards/")
for f in dict.fromkeys(re.findall(r'["\'`]([^"\'`]+\.(?:csv|json|tsv))',b)): print("AW",f)
b=get("https://jmlr.org/tmlr/papers/")
m=[x.start() for x in re.finditer(r">\s*Featured",b)];print("TMLR featured",len(m));print("ITEM",c(b[m[3]-1500:m[3]+700]) if len(m)>3 else "")
print("certs",{k:b.count(k) for k in("Featured Certification","Outstanding","text-bg-warning","text-bg-primary","text-bg-danger","text-bg-info",'class="item"',"<li","December 2026","2026")})
b=get("https://www.auai.org/uai2026/accepted_papers");m=b.find("collapse\" id")
print("UAI",c(b[m-300:m+900]));import collections
print(collections.Counter(re.findall(r"<!-- Oral or spotlight -->\s*(.*?)\s*<!-- Author",b,re.S)).most_common(12))
b=get("https://www.auai.org/uai2026/best_papers");i=b.find("<h1>");print("UAIBEST",c(b[i:i+1800]))
for x in("https://blog.siggraph.org/robots.txt","https://asia.siggraph.org/robots.txt","https://www.realtimerendering.com/robots.txt","https://kesen.realtimerendering.com/robots.txt"):print("ROB",x,repr(get(x)[:400]))
for x in("https://blog.siggraph.org/2026/05/siggraph-2026-technical-papers-awards-best-papers-honorable-mentions-and-test-of-time.html","https://asia.siggraph.org/2026/program/award-winners/","https://asia.siggraph.org/2026/program/technical-papers/","https://asia.siggraph.org/2025/program/award-winners/","https://www.realtimerendering.com/kesen/siga2026Papers.htm","https://www.realtimerendering.com/kesen/sig2026.html","https://www.realtimerendering.com/kesen/siga2026.html","https://kesen.realtimerendering.com/sig2026.html"):
    z=get(x);time.sleep(2);print("\n==",x,len(z),z[:60] if z[0]=="!" else "")
    if z[0]!="!":
        i=max(0,(re.search(r"Best Paper|<dt|<dl",z[8000:]) or re.search("",z)).start()+8000);print("RAW",c(z[i-200:i+2300]))
for d in("SIGGRAPH2026","SIGGRAPHAsia2026","SIGGRAPH_Asia2026","SIGGRAPH2025","3DV2026","UAI2026"):
    z=get(f"https://datasets-server.huggingface.co/first-rows?dataset=ai-conferences/{d}&config=default&split=train");print("\nHF",d,z[:900])
z=get("https://huggingface.co/api/datasets?author=ai-conferences&limit=300");print([x["id"].split("/")[1] for x in json.loads(z)] if z[0]=="[" else z)
