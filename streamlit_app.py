from pathlib import Path
import re
from openpyxl import load_workbook
import streamlit as st

ROOT=Path(__file__).resolve().parent
PRODUCTS=ROOT/"products"; ASSETS=ROOT/"assets"
EXTS={".jpg",".jpeg",".png",".webp",".gif"}
CAT_ORDER={"R":0,"E":1,"N":2}
CAT_NAMES={"R":"Rings / 戒指","E":"Earrings / 耳環","N":"Necklaces / 項鍊"}
PAT=re.compile(r"^\s*([REN])\D*(\d+)\D*$",re.I)
NUM=re.compile(r"^\D*(\d+)\D*$")

st.set_page_config(page_title="N1 DESIGN SG | Jewelry Collection",page_icon="💎",layout="wide")
st.markdown("""
<style>
.stApp{background:#fbf7f0;color:#29231d}
.block-container{max-width:1400px;padding-top:1.2rem;padding-bottom:5rem}
.brand{font-family:Georgia,serif;letter-spacing:2px;font-size:clamp(24px,3vw,38px);text-align:center;color:#29231d}
.subbrand{text-align:center;color:#987744;letter-spacing:2px;font-size:11px;margin:4px 0 16px}
section[data-testid="stSidebar"]{background:#fffaf4;border-right:1px solid #e8dccb}
div[data-testid="stButton"] button{border-radius:24px;border:1px solid #d9c6a5;background:#fffaf4;color:#604b2d}
div[data-testid="stButton"] button:hover{border-color:#b58b4b;color:#8a672e}
div[data-testid="stImage"] img{border-radius:12px}
.product-sku{color:#98733a;font-size:14px;font-weight:700}
.product-title{font-size:19px;font-weight:600;margin-top:5px;line-height:1.4}
.product-price{color:#987744;font-weight:700;font-size:21px;line-height:1.45}
.product-description{font-size:17px;line-height:1.65;color:#665f56}\n[data-testid="stToolbar"], [data-testid="stHeader"], [data-testid="stDecoration"], #MainMenu, footer,
[data-testid="stAppDeployButton"], [data-testid="stStatusWidget"], [data-testid="stFeedback"],
.viewerBadge_container, [class*="viewerBadge"], [class*="appDeployButton"], [class*="feedbackButton"]{
visibility:hidden!important;height:0!important;display:none!important;opacity:0!important;pointer-events:none!important
}\na.ig{display:inline-block;background:#b58b4b;color:white!important;text-decoration:none;padding:10px 18px;border-radius:22px;font-weight:600}
@media(max-width:600px){.block-container{padding-left:.7rem;padding-right:.7rem}.product-title{font-size:17px}.product-price{font-size:20px}.product-description{font-size:16px;line-height:1.6}}
</style>
""",unsafe_allow_html=True)

def scan_products():
    items=[]
    if not PRODUCTS.exists(): return items
    for f in PRODUCTS.rglob("*"):
        if not f.is_file() or f.suffix.lower() not in EXTS: continue
        stem=f.stem.strip(); m=PAT.fullmatch(stem); cat=num=None
        if m: cat=m.group(1).upper(); num=int(m.group(2))
        else:
            for par in f.relative_to(PRODUCTS).parents:
                if str(par)==".": continue
                n=par.name.strip().lower()
                if n in {"r","ring","rings"}: cat="R"
                elif n in {"e","earring","earrings"}: cat="E"
                elif n in {"n","necklace","necklaces"}: cat="N"
                else:
                    fm=re.match(r"^(R|E|N)(?:\b|[\s_-].*)$",par.name.strip(),re.I)
                    if fm: cat=fm.group(1).upper()
                if cat: break
            nm=NUM.fullmatch(stem)
            if cat and nm: num=int(nm.group(1))
        if cat in CAT_ORDER and num is not None:
            items.append({"sku":f"{cat}{num:02d}","category":cat,"number":num,"path":f})
    items.sort(key=lambda p:(CAT_ORDER[p["category"]],p["number"],str(p["path"]).lower()))
    return items

def load_info():
    info={}; f=ROOT/"product_info.xlsx"
    if not f.exists(): return info
    try:
        ws=load_workbook(f,data_only=True).active; headers=[str(c.value or "").strip() for c in ws[1]]
        for row in ws.iter_rows(min_row=2,values_only=True):
            d={headers[i]:row[i] for i in range(min(len(headers),len(row)))}
            sku=str(d.get("SKU") or "").strip().upper()
            if sku: info[sku]={k:str(v).strip() for k,v in d.items() if v is not None and str(v).strip()}
    except Exception as ex: st.warning(f"Could not read product_info.xlsx: {ex}")
    return info

products=scan_products(); details=load_info()
for p in products: p.update(details.get(p["sku"],{}))
st.markdown('<div class="brand">N1 DESIGN SG</div><div class="subbrand">Elegance · Sustainability · Pearl</div>',unsafe_allow_html=True)
hero=ASSETS/"mainpage.jpg"
if hero.exists(): st.image(str(hero),use_container_width=True)
else: st.warning("Homepage artwork missing: please keep assets/mainpage.jpg in the project.")
st.markdown("### Jewelry Collection")
st.caption("Thoughtfully curated jewelry inspired by nature, elegance and timeless beauty.")
st.markdown('<a class="ig" href="https://www.instagram.com/n1designsg/" target="_blank">Contact on Instagram ↗</a>',unsafe_allow_html=True)

t_shop,t_news,t_pearl,t_story=st.tabs(["Shop All","NEWS","Pearl Story","Our Story"])
with t_news:
    st.markdown("## NEWS")
    st.caption("Pop-up events, new launches and special offers.")
    st.markdown("Stay tuned for updates from N1 DESIGN SG.")
    st.write("We’ll share upcoming pop-up booth locations, new collection announcements and limited-time promotions here.")
with t_pearl:
    st.markdown("## Pearl Story")
    pic=ASSETS/"pearl_story.jpg"
    if pic.exists(): st.image(str(pic),use_container_width=True)
    st.markdown("### Nature’s beauty, one pearl at a time")
    st.write("Pearls come in many origins, colors, shapes and finishes. From the soft glow of freshwater pearls to the luminous character of saltwater varieties, each pearl has its own distinctive charm.")
    st.write("We believe the beauty of a pearl is not only in its shine, but also in its individuality. Discover the colors and shapes you love, and choose a piece that feels personal to you.")
    st.caption("Pearl luster, surface, shape and color all contribute to its look. Natural variations are part of what makes every pearl special.")
with t_story:
    st.markdown("## Our Story")
    st.markdown("### Elegance · Sustainability · Pearl")
    st.markdown("**Our Mission — Beauty with meaning**")
    st.write("N1 DESIGN SG is inspired by Asia’s rich heritage, artistry and natural treasures. We curate elegant jewelry with a focus on natural pearls and thoughtful design, making timeless beauty more accessible for everyday expression.")
    st.markdown("**Our Vision — Style in harmony with nature**")
    st.write("We envision a world where beauty, sustainability and happiness coexist in harmony. Through jewelry that celebrates individuality and nature, we hope to inspire people to express their own style while appreciating the world around us.")
    st.markdown("**Design Inspiration — Inspired by nature, made for you**")
    st.write("Soft forms, luminous pearls and delicate details guide our aesthetic. Each collection is selected to feel graceful, versatile and meaningful—whether you’re treating yourself or choosing a gift.")
    ref=ASSETS/"our_story_reference.jpg"
    if ref.exists(): st.image(str(ref),use_container_width=True)
with t_shop:
    st.markdown("## Shop All / 全部商品")
    category=st.radio("Browse categories",["All Products","Rings","Earrings","Necklaces"],horizontal=True)
    cmap={"All Products":"ALL","Rings":"R","Earrings":"E","Necklaces":"N"}
    cat=cmap[category]; filtered=products if cat=="ALL" else [p for p in products if p["category"]==cat]
    st.caption(f"{len(filtered)} products")
    if not products: st.info("No products found. Add photos in products/ using names like E (1).png, N (2).jpg or R (3).")
    elif not filtered: st.info("No products in this category yet.")
    else:
        # 2-column grid is touch-friendly; Streamlit adapts the layout for narrow screens.
        for i in range(0,len(filtered),2):
            cols=st.columns(2,gap="small")
            for col,p in zip(cols,filtered[i:i+2]):
                d=p
                with col:
                    st.image(str(p["path"]),use_container_width=True)
                    st.markdown(f'<div class="product-title">{d.get("Name_EN") or CAT_NAMES[p["category"]].split(" / ")[0]}</div>',unsafe_allow_html=True)
                    if d.get("Description_EN"): st.markdown("<div class=\"product-description\">"+str(d["Description_EN"])+"</div>",unsafe_allow_html=True)
                    if d.get("Price_SGD"): st.markdown(f'<div class="product-price">S$ {d["Price_SGD"]}</div>',unsafe_allow_html=True)
                    if st.button("View details",key="view_"+p["sku"],use_container_width=True):
                        st.session_state["selected_sku"]=p["sku"]
# Product details open in a centered Streamlit dialog instead of appearing at page bottom.
selected=st.session_state.get("selected_sku")
selected_product=next((x for x in products if x["sku"]==selected),None)

@st.dialog("Product Details", width="large")
def show_product_details(p):
    left,right=st.columns([1.05,1],gap="large")
    with left:
        st.image(str(p["path"]),use_container_width=True)
    with right:
        st.markdown(f"### {p.get('Name_EN') or CAT_NAMES[p['category']].split(' / ')[0]}")
        st.caption(f"Product code: {p['sku']}")
        if p.get("Name_ZH"): st.caption(p["Name_ZH"])
        if p.get("Price_SGD"): st.markdown(f'<div class="product-price">S$ {p["Price_SGD"]}</div>',unsafe_allow_html=True)
        st.write(p.get("Description_EN") or "A timeless piece to complement your personal style.")
        if p.get("Description_ZH"): st.caption(p["Description_ZH"])
        if p.get("Material"): st.write("Material: "+p["Material"])
        if p.get("Availability"): st.write("Availability: "+p["Availability"])
        st.markdown("[Enquire on Instagram ↗](https://www.instagram.com/n1designsg/)")
    if st.button("Close details",use_container_width=True):
        st.session_state.pop("selected_sku",None)
        st.rerun()

if selected_product:
    show_product_details(selected_product)
