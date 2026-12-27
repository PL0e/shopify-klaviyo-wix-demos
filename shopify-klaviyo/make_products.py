"""Builds products.csv in Shopify's product import format for the Mareva Skin demo store."""
import csv

HEAD = ["Handle", "Title", "Body (HTML)", "Vendor", "Product Category", "Type", "Tags", "Published",
        "Option1 Name", "Option1 Value", "Variant SKU", "Variant Inventory Qty", "Variant Inventory Policy",
        "Variant Fulfillment Service", "Variant Price", "Variant Compare At Price", "Variant Requires Shipping",
        "Variant Taxable", "Image Src", "Image Alt Text", "SEO Title", "SEO Description", "Status"]

P = [
    ("gentle-gel-cleanser", "Gentle Gel Cleanser", 18, None, "Cleanser", "cleanser, morning, evening, all-skin",
     "A soft gel cleanser that removes sunscreen, makeup and the day's grime without leaving skin tight.",
     ["Low-foam gel, rinses clean", "Fragrance-free", "Use morning and evening", "150 ml"],
     "Gentle Gel Cleanser for Daily Use | Mareva Skin",
     "A fragrance-free gel cleanser that rinses clean and never leaves skin tight. Use it morning and night. 150 ml."),
    ("vitamin-c-brightening-serum", "Vitamin C Brightening Serum", 32, None, "Serum", "serum, morning, vitamin-c, bestseller",
     "A lightweight morning serum with vitamin C for skin that looks brighter and more even.",
     ["Lightweight, absorbs fast", "Apply after cleansing, before sunscreen", "Airless pump keeps it fresh", "30 ml"],
     "Vitamin C Brightening Serum | Mareva Skin",
     "A lightweight vitamin C serum for a brighter, more even look. Apply each morning before sunscreen. 30 ml."),
    ("hydra-barrier-moisturizer", "Hydra Barrier Moisturizer", 28, None, "Moisturizer", "moisturizer, morning, evening, dry-skin",
     "A cushiony cream with ceramides and glycerin that keeps skin soft and comfortable all day.",
     ["Ceramides and glycerin", "Non-greasy finish", "Works under makeup", "50 ml"],
     "Hydra Barrier Moisturizer with Ceramides | Mareva Skin",
     "A soft, non-greasy cream with ceramides and glycerin that keeps skin comfortable all day. 50 ml."),
    ("daily-mineral-sunscreen-spf-50", "Daily Mineral Sunscreen SPF 50", 24, None, "Sunscreen", "sunscreen, morning, spf, bestseller",
     "A sheer mineral sunscreen for everyday wear, with no white cast on most skin tones.",
     ["SPF 50 mineral filters", "Sheer, light finish", "Last step of your morning routine", "50 ml"],
     "Daily Mineral Sunscreen SPF 50 | Mareva Skin",
     "A sheer SPF 50 mineral sunscreen for everyday wear. The last step of your morning routine. 50 ml."),
    ("overnight-repair-mask", "Overnight Repair Mask", 30, None, "Mask", "mask, evening, dry-skin",
     "A rich sleeping mask you smooth on as the last step at night, so you wake up to soft skin.",
     ["Use 2 to 3 nights a week", "Rich but not sticky", "Last step at night", "75 ml"],
     "Overnight Repair Sleeping Mask | Mareva Skin",
     "A rich overnight mask for soft, comfortable skin by morning. Use 2 to 3 nights a week. 75 ml."),
    ("morning-routine-bundle", "Morning Routine Bundle", 64, 74, "Bundle", "bundle, morning, bestseller, gift",
     "Everything for a simple 3-step morning: cleanse, brighten, protect. Save $10 compared with buying each product.",
     ["Gentle Gel Cleanser (150 ml)", "Vitamin C Brightening Serum (30 ml)", "Daily Mineral Sunscreen SPF 50 (50 ml)",
      "Save $10"],
     "Morning Skincare Routine Bundle: Cleanse, Brighten, Protect | Mareva Skin",
     "Our 3-step morning routine in one set: cleanser, vitamin C serum and SPF 50 sunscreen. Save $10."),
]

CDN = "https://cdn.shopify.com/s/files/1/1017/2360/3248/files/"  # photos already in the store's Files library
ALT = {
    "gentle-gel-cleanser": "Mareva Skin Gentle Gel Cleanser, white squeeze tubes on a peach block",
    "vitamin-c-brightening-serum": "Mareva Skin Vitamin C Brightening Serum in a glass dropper bottle",
    "hydra-barrier-moisturizer": "Mareva Skin Hydra Barrier Moisturizer, open jar of cream on a stone",
    "daily-mineral-sunscreen-spf-50": "Mareva Skin Daily Mineral Sunscreen SPF 50, pink tube on a wooden shelf",
    "overnight-repair-mask": "Mareva Skin Overnight Repair Mask, open jar on a stone against a dark background",
    "morning-routine-bundle": "Mareva Skin Morning Routine Bundle: cleanser, vitamin C serum and SPF 50 sunscreen",
}

with open(r"D:\portfolio-demos\shopify-klaviyo\products.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(HEAD)
    for i, (h, t, price, cmp, typ, tags, intro, bullets, seo_t, seo_d) in enumerate(P, 1):
        body = f"<p>{intro}</p><ul>" + "".join(f"<li>{b}</li>" for b in bullets) + "</ul>"
        w.writerow([h, t, body, "Mareva Skin", "Health & Beauty > Personal Care > Cosmetics > Skin Care", typ, tags, "TRUE",
                    "Title", "Default Title", f"MRV-{i:03d}", 100, "deny", "manual", f"{price:.2f}",
                    f"{cmp:.2f}" if cmp else "", "TRUE", "TRUE", f"{CDN}{h}.jpg", ALT[h], seo_t, seo_d, "active"])
print("products.csv written:", len(P), "products")
