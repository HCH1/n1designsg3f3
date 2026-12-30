from pathlib import Path
import json, re
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent
PRODUCTS_DIR = ROOT / "products"
EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
CATEGORY_ORDER = {"R": 0, "E": 1, "N": 2}
FILENAME_PATTERN = re.compile(r"^\s*([REN])\D*(\d+)\D*$", re.I)
NUMBER_PATTERN = re.compile(r"^\D*(\d+)\D*$")

def scan():
    found=[]
    for f in PRODUCTS_DIR.rglob("*"):
        if not f.is_file() or f.suffix.lower() not in EXTENSIONS: continue
        stem=f.stem.strip(); m=FILENAME_PATTERN.fullmatch(stem); cat=num=None
        if m: cat=m.group(1).upper(); num=int(m.group(2))
        else:
            for parent in f.relative_to(PRODUCTS_DIR).parents:
                if str(parent)==".": continue
                name=parent.name.strip().lower()
                if name in {"r","ring","rings"}: cat="R"
                elif name in {"e","earring","earrings"}: cat="E"
                elif name in {"n","necklace","necklaces"}: cat="N"
                else:
                    fm=re.match(r"^(R|E|N)(?:\b|[\s_-].*)$",parent.name.strip(),re.I)
                    if fm: cat=fm.group(1).upper()
                if cat: break
            nm=NUMBER_PATTERN.fullmatch(stem)
            if cat and nm: num=int(nm.group(1))
        if cat in CATEGORY_ORDER and num is not None:
            found.append({"sku":f"{cat}{num:02d}","category":cat,"number":num,"src":f.relative_to(ROOT).as_posix()})
    found.sort(key=lambda x:(CATEGORY_ORDER[x["category"]],x["number"],x["src"].lower()))
    return found

def read_info():
    path=ROOT/"product_info.xlsx"; info={}
    if not path.exists(): return info
    try:
        ws=load_workbook(path,data_only=True).active
        headers=[str(c.value or "").strip() for c in ws[1]]
        for row in ws.iter_rows(min_row=2,values_only=True):
            d={headers[i]:row[i] for i in range(min(len(headers),len(row)))}
            sku=str(d.get("SKU") or "").strip().upper()
            if not sku: continue
            info[sku]={k:str(v).strip() for k,v in d.items() if v is not None and str(v).strip()}
    except Exception as e: print("Excel read warning:",e)
    return info

items=scan(); info=read_info()
for p in items:
    d=info.get(p["sku"],{})
    p.update({"name_en":d.get("Name_EN",""),"name_zh":d.get("Name_ZH",""),
      "price_sgd":d.get("Price_SGD",""),"description_en":d.get("Description_EN",""),
      "description_zh":d.get("Description_ZH",""),"material":d.get("Material",""),
      "availability":d.get("Availability","")})
html_path=ROOT/"index.html"; html=html_path.read_text(encoding="utf-8")
start="/* N1_CATALOG_START */"; end="/* N1_CATALOG_END */"
block=start+"\nwindow.N1_PRODUCTS = "+json.dumps(items,ensure_ascii=False)+";\n"+end
if start not in html or end not in html: raise SystemExit("Catalog markers missing in index.html")
html=re.sub(re.escape(start)+r".*?"+re.escape(end),lambda _:block,html,flags=re.S)
html_path.write_text(html,encoding="utf-8")
counts={c:sum(p["category"]==c for p in items) for c in CATEGORY_ORDER}
print(f"Catalog generated: {len(items)} products | Rings {counts['R']} | Earrings {counts['E']} | Necklaces {counts['N']}")
if not items: print("No products recognized. Name files E (1).png / N (2).jpg / R (3).webp or put number-only images inside category folders.")
print("Open index.html to preview locally or upload the full folder to Netlify.")
