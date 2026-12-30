N1 DESIGN SG Website v3 – Static HTML + Streamlit
================================================

What's new
- Sticky professional top navigation: NEWS, Pearl Story, Our Story, Shop All, Rings, Earrings, Necklaces.
- Pearl Story section uses the supplied pearl-type infographic (assets/pearl_story.jpg).
- Our Story section includes brand mission, vision and design inspiration copy, with supplied reference graphic.
- Mobile-first responsive layout: larger mobile hero, 2-column product cards on phones, swipeable category pills, readable text, sticky Instagram contact CTA.
- Product cards can show Name_EN, Description_EN and Price_SGD from product_info.xlsx. Details modal also supports Chinese name/description, material and availability.
- SKU is used behind the scenes to match the Excel row to image; shoppers don't see it on HTML product cards.
- If optional Excel fields are blank, the website uses category-based default product names/descriptions and hides the price.
- Product images are scanned recursively inside products/ and subfolders.

Folders/files
- index.html                  static website preview and Netlify deployment
- streamlit_app.py            Streamlit Cloud app entry point
- products/                   product photos; auto-scanned recursively
- assets/mainpage.jpg          homepage banner artwork
- assets/pearl_story.jpg       supplied pearl classification infographic
- assets/our_story_reference.jpg supplied Our Story reference artwork
- product_info.xlsx            editable product information template
- generate_catalog.py          scan images + Excel, update HTML catalog
- generate_catalog.bat         Windows one-click catalog refresh
- requirements.txt             Streamlit dependencies
- run_local.bat                run locally on Windows

Product filename convention
- R (1).png / R01.png / products/R/R (1).jpg = Ring SKU R01
- E (3).png / E03.jpg / products/E/E (3).png = Earring SKU E03
- N (5).png / N05.webp / products/N/N (5).jpg = Necklace SKU N05
- Number-only image names are supported inside category folders: products/R/1.png, products/E/2.jpg, products/N/3.webp.
- Categories: R = Rings, E = Earrings, N = Necklaces.
- Use unique numbers within each category to avoid SKU duplicates.

Excel workflow
1. Open product_info.xlsx -> Products sheet.
2. Add/edit rows and use SKU exactly as generated from the product photo name (e.g. E01, N05, R12).
3. Optional fields: Name_EN, Name_ZH, Price_SGD, Description_EN, Description_ZH, Material, Availability.
4. Leave any field blank to use the website's default text / hide price.
5. Save as product_info.xlsx in the project root.
6. For local HTML/Netlify preview, double-click generate_catalog.bat, then open index.html.
7. Streamlit reads the Excel when the app loads; no BAT required for Streamlit. Commit the edited workbook and product photos to GitHub and redeploy/reboot the app.

Netlify quick deploy (static site)
1. Extract the ZIP.
2. Double-click generate_catalog.bat to regenerate product catalog from current images and Excel.
3. Preview by opening index.html in Chrome.
4. Drag the extracted project folder (or upload its contents) into Netlify manual deploy. Make sure index.html is at the published site's root, not inside an extra nested folder.
5. Existing Netlify site URL remains the same when you deploy a new version to the same site.

Streamlit Community Cloud
1. Upload the contents of this project folder to a GitHub repository (index.html can remain; Streamlit uses streamlit_app.py).
2. Keep streamlit_app.py, requirements.txt, product_info.xlsx, products/ and assets/ at repository root.
3. Streamlit Community Cloud -> Create app -> choose repository, branch and main file streamlit_app.py -> Deploy.
4. The app gets a stable *.streamlit.app URL.
5. For weekly updates, update images / Excel in GitHub and commit. Same Streamlit app URL stays unchanged.

Notes
- This is a showcase/catalog with Instagram enquiry, not payment checkout.
- If the GitHub repository is public, product photos and Excel are public. Do not include confidential or customer information.
- Streamlit Cloud has free-tier usage/resource limits; very large image libraries or heavy traffic may affect performance.
- Keep product images compressed reasonably (web JPG/WebP recommended) for fast mobile loading.


V3a UPDATE:
- Shop All is the default landing page; products appear directly below the hero.
- NEWS, Pearl Story and Our Story are separate top-navigation pages (not stacked on the homepage).
- Brand tagline updated to: Elegance · Sustainability · Pearl.

V3B DEBUG FIX (2026-12-30)
--------------------------
Fixed the Windows BAT error:
  ModuleNotFoundError: No module named 'openpyxl'

This was a missing Python package in the Python interpreter used by the BAT,
not an error in the Excel workbook itself. The updated BAT now checks whether
the Python launcher is available, installs openpyxl into that interpreter,
then runs generate_catalog.py. It also prints clearer messages if Python,
pip, or installation is unavailable.

If installation fails, manually open Command Prompt in this folder and run:
  py -3 -m pip install --user openpyxl
  py -3 generate_catalog.py

The requirements.txt already lists openpyxl for Streamlit deployment.

V3C UPDATE
----------
- NEWS page title is now NEWS and the three sample promo cards have been removed.
  NEWS is now a clean page for future pop-up booth notices, collection updates
  and special promotions.
- Added Contact Us as the final top navigation item.
- Contact form fields: buyer name, contact email and message.
- Recipient: theonee730801@gmail.com.
- Static HTML form opens the buyer's configured email app via mailto; it does not
  send email directly from the website. Streamlit form similarly prepares an
  email link. For direct server-side sending, a secure email service/SMTP setup
  would be required (credentials must never be placed in public HTML or GitHub).


STREAMLIT DEPLOYMENT FIX (2026-12-30)
-----------------------------------
The uploaded requirements.txt had escaped newline characters instead of real line breaks,
which can cause Streamlit Cloud's dependency installation to fail. The corrected file now
contains one dependency per line:
  streamlit>=1.35.0
  openpyxl>=3.1.0
The ZIP also excludes the local .git history folder. For GitHub deployment, extract the ZIP
and upload the CONTENTS of n1designsg3c/ to the repository root (not the enclosing folder).
Then set Streamlit's main file to streamlit_app.py.


N1 DESIGN SG v3e updates:
- Removed the Contact Us tab.
- Enlarged product card title, description and price text, with mobile-friendly sizing.
- Added CSS to hide Streamlit toolbar/header/decorative controls where supported by Streamlit Cloud.
- Streamlit platform toolbar is controlled by the hosting platform; CSS may not hide every external menu/icon in all UI versions.


N1 DESIGN SG update notes (f2):
- All current product images in products/ have been converted to JPG (quality 90).
- Product SKU scanning and Excel metadata are retained; catalog regenerated with JPG image paths.
- Streamlit bottom catalog instruction text removed.
- CSS added to hide Streamlit floating deploy/status/feedback badges where supported by Streamlit Cloud.
- Upload all files and folders at repository root; main file: streamlit_app.py.

V3F3 PRODUCT DETAILS UX UPDATE
- In the Streamlit app, clicking View details opens a centered dialog/modal with the product photo and information.
- Product details no longer render at the bottom of the page.
- Close details button closes the dialog and returns to the catalog.
- Standalone index.html already uses a centered product detail modal for the browser preview.
