import shopify
import requests
import os

# ── إعداد Shopify ──────────────────────────────────────────────
session = shopify.Session(
    "aurasynapse.myshopify.com",
    "2024-04",
    os.environ["SHOPIFY_TOKEN"]
)
shopify.ShopifyResource.activate_session(session)

# ── جلب منتج من Supliful عبر REST API ──────────────────────────
def get_supliful_product():
    headers = {"Authorization": f"Bearer {os.environ['SUPLIFUL_API_KEY']}"}
    resp = requests.get("https://api.supliful.com/v1/catalog?limit=1", headers=headers)
    resp.raise_for_status()
    data = resp.json()
    return data["products"][0] if "products" in data else data[0]

# ── إنشاء المنتج في Shopify ─────────────────────────────────────
def run_automation():
    p = get_supliful_product()
    prod = shopify.Product()
    prod.title       = f"AuraSynapse | {p['name']}"
    prod.body_html   = (
        f"<h3>{p['name']}</h3>"
        f"<p>{p.get('description', '')}</p>"
        f"<p>صُمم للأداء الذهني الفائق.</p>"
    )
    prod.product_type = "Neural Supplement"
    prod.status       = "active"
    prod.save()
    print(f"✅ تم إطلاق «{prod.title}» في متجر AuraSynapse بنجاح!")

if __name__ == "__main__":
    run_automation()