import shopify, os
from supliful import Supliful
session = shopify.Session("aurasynapse.myshopify.com", '2024-04', os.environ['SHOPIFY_TOKEN'])
shopify.ShopifyResource.activate_session(session)
supliful = Supliful(api_key=os.environ['SUPLIFUL_API_KEY'])
def run_automation():
    p = supliful.get_catalog(limit=1)[0]
    prod = shopify.Product()
    prod.title = f"AuraSynapse | {p['name']}"
    prod.body_html = f"<h3>{p['name']}</h3><p>{p['description']}</p>"
    prod.product_type = "Neural Supplement"
    prod.status = "active"
    prod.save()
    print("تم")
if __name__ == "__main__": run_automation()
