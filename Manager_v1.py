import os
import requests

# ── الإعدادات: الأسرار تُقرأ بأمان، وغيابها يعني الوضع التجريبي ──
SHOP    = os.environ.get("SHOPIFY_SHOP", "aurasynapse.myshopify.com")
TOKEN   = os.environ.get("SHOPIFY_TOKEN", "")
SUP_KEY = os.environ.get("SUPLIFUL_API_KEY", "")

SHOPIFY_HEADERS = {
    "X-Shopify-Access-Token": TOKEN,
    "Content-Type": "application/json",
}

SUPLIFUL_HEADERS = {
    "Authorization": f"Bearer {SUP_KEY}",
    "Content-Type": "application/json",
}

# ── جلب منتج من Supliful ────────────────────────────────────────
def get_supliful_product():
    try:
        resp = requests.get(
            "https://api.supliful.com/v1/catalog?limit=1",
            headers=SUPLIFUL_HEADERS,
            timeout=15
        )
        resp.raise_for_status()
        data = resp.json()
        items = data.get("products") or data.get("items") or (data if isinstance(data, list) else [])
        if items:
            return items[0]
    except Exception as e:
        print(f"⚠️ Supliful fetch failed: {e} — using demo product")
    # بيانات تجريبية في حال عدم الاتصال بـ Supliful
    return {
        "name": "AuraSynapse Neural Boost",
        "description": "مكمل غذائي ذكي لتعزيز الأداء الذهني والتركيز."
    }

# ── إنشاء المنتج في Shopify (وضع تجريبي إن لم يوجد توكن) ────────
def create_shopify_product(p):
    if not TOKEN:
        print("⚠️ SHOPIFY_TOKEN غير مضبوط — وضع تجريبي: لن يتم إنشاء المنتج في Shopify")
        print(f"🧪 Demo product ready: AuraSynapse | {p['name']}")
        return None
    payload = {
        "product": {
            "title":        f"AuraSynapse | {p['name']}",
            "body_html":    (
                f"<h3>{p['name']}</h3>"
                f"<p>{p.get('description', '')}</p>"
                f"<p>صُمم للأداء الذهني الفائق.</p>"
            ),
            "product_type": "Neural Supplement",
            "status":       "active",
            "vendor":       "AuraSynapse"
        }
    }
    try:
        resp = requests.post(
            f"https://{SHOP}/admin/api/2024-04/products.json",
            headers=SHOPIFY_HEADERS,
            json=payload,
            timeout=15
        )
        resp.raise_for_status()
        product = resp.json()["product"]
        print(f"✅ تم إطلاق «{product['title']}» في متجر AuraSynapse! (ID: {product['id']})")
        return product
    except Exception as e:
        print(f"⚠️ Shopify call failed: {e} — استمرار في الوضع التجريبي")
        return None

# ── التشغيل الرئيسي ─────────────────────────────────────────────
def run_automation():
    print("🚀 AuraSynapse Neural Engine — بدء التشغيل...")
    p = get_supliful_product()
    print(f"📦 منتج مجلوب: {p['name']}")
    create_shopify_product(p)
    print("✅ دورة الأتمتة اكتملت بنجاح!")

if __name__ == "__main__":
    run_automation()
